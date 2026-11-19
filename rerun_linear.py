"""Run: python rerun_linear.py [--method linear] [--tag NAME] [--smoke].

Expected full wall time: roughly 1-2 minutes on the archive laptop, uncertain
for linear (archives imply 41.35 s timed work, excluding setup/validation).
Run plugged in, same power mode, other applications closed.
Smoke runs only tiny cells in _smoke_out/ and removes that folder afterwards.
T1/structured optima absent from the archive are checked by an untimed,
same-session pairs-versus-linear post-pass (about 2.01 s archived solver work,
excluding reconstruction/import overhead and any linear speed difference).
Estimate source: results/{edge,mc}-bench-20261017.json. Timed work sums
T1 avg*5, edge MC avg*3, structured/edge min*3, controlled MC median*5.
Post-pass proxy: 2 * (5 * sum(T1 avg) + sum(structured t)); generators and
test/validation work are additional. These are estimates, not new measurements.
"""

import argparse
import copy
import json
import math
import os
from pathlib import Path
import platform
import re
import shutil
import subprocess
import sys
from datetime import datetime, timezone


HERE = Path(__file__).resolve().parent
METHODS = ('linear', 'pairs', 'kk')


def checked_tag(tag):
    if not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_-]*', tag):
        raise ValueError('tag must contain only letters, digits, underscores or hyphens')
    return tag


def benchmark_options(default):
    parser = argparse.ArgumentParser()
    group = parser.add_mutually_exclusive_group()
    group.add_argument('--output', type=Path)
    group.add_argument('--tag', type=checked_tag)
    parser.add_argument('--smoke', action='store_true')
    args = parser.parse_args()
    output = Path(default)
    if args.output:
        output = args.output.resolve()
    elif args.tag:
        output = output.with_name(output.name.replace('-20261017', '-' + args.tag))
    if args.smoke:
        smoke_root = HERE / '_smoke_out'
        output = args.output.resolve() if args.output else smoke_root / output.name
        if output.parent != smoke_root:
            parser.error('--smoke output must be directly inside _smoke_out/')
        smoke_root.mkdir(exist_ok=True)
    if (args.output or args.tag or args.smoke) and output.exists():
        raise FileExistsError(f'refusing existing output: {output}')
    return args, output


def benchmark_metadata(method, smoke):
    started = datetime.now(timezone.utc).isoformat()
    processor = platform.processor()
    cpu_name = ''
    if sys.platform == 'win32':
        import winreg
        try:
            with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE,
                                r'HARDWARE\DESCRIPTION\System\CentralProcessor\0') as key:
                cpu_name = winreg.QueryValueEx(key, 'ProcessorNameString')[0].strip()
        except FileNotFoundError:
            pass  # Optional registry name; platform.processor is still recorded.
    def git(*args):
        return subprocess.run(['git', *args], cwd=HERE, check=True,
                              capture_output=True, text=True, timeout=2).stdout.strip()
    return {'date': datetime.now().strftime('%Y-%m-%d'), 'method': method, 'cpu_model': ' / '.join(x for x in (processor, cpu_name) if x),
            'python_version': platform.python_version(), 'git_commit': git('rev-parse', 'HEAD'),
            'git_dirty': bool(git('status', '--porcelain')), 'start_time': started,
            'smoke': smoke}


def read_result(path, method=None):
    with path.open(encoding='utf-8') as stream:
        result = json.load(stream)
    if method is not None and result['meta']['method'] != method:
        raise ValueError(f'{path}: method {result["meta"]["method"]!r} != {method!r}')
    return result


def cells(result, kind):
    """Canonical timing-cell keys, with exact objective fields when archived.

    T1 reports all three displayed statistics; they share per-trial optima.
    The edge MC optimum is its ordered Kstar list, not the attained distance.
    """
    out = {}

    def add(key, seconds, values):
        if key in out:
            raise ValueError(f'duplicate cell: {key}')
        if not isinstance(seconds, (int, float)) or not math.isfinite(seconds) or seconds <= 0:
            raise ValueError(f'invalid timing: {key}: {seconds!r}')
        out[key] = (seconds, values)

    if kind == 'edge':
        for row in result['T1']:
            for statistic in ('avg', 'min', 'max'):
                add(('T1', row['n'], row['K'], statistic), row[statistic],
                    {'values': row.get('values')})
        for row in result['mc']:
            for method in ('doubling', 'oneshot'):
                add(('mc', row['n'], method), row[method]['avg'],
                    {'Kstar': row['Kstar']})
        for family, rows in result['structured'].items():
            for row in rows:
                add(('structured', family, row['n']), row['t'], {'val': row.get('val')})
        for row in result['edge']:
            for method in ('lei', 'alg1'):
                if method in row:
                    add(('edge', row['family'], row['n'], row['K'], method),
                        row[method], {'val': row['val']})
    elif kind == 'mc':
        for row in result['rows']:
            for method in ('doubling', 'oneshot'):
                add(('controlled-mc', row['family'], row['n'], row['trial'], row['alpha'], method),
                    row[method]['median'], {name: row.get(name) for name in
                                            ('F0', 'Fn', 'D', 'Kstar')})
    else:
        raise ValueError(f'unknown result schema: {kind}')
    if not out:
        raise ValueError(f'empty result: {kind}')
    return out


def compare(old, new, kind, verified=None):
    before, after = cells(old, kind), cells(new, kind)
    verified = verified or {}
    problems = []
    if before.keys() != after.keys() or len(before) != len(after):
        problems.append(f'{kind}: counts old={len(before)}, new={len(after)}')
        problems.extend(f'missing: {key}' for key in sorted(before.keys() - after.keys()))
        problems.extend(f'extra: {key}' for key in sorted(after.keys() - before.keys()))
    for key in sorted(before.keys() & after.keys()):
        old_values, new_values = before[key][1], after[key][1]
        for field in old_values.keys() | new_values.keys():
            a, b = old_values.get(field), new_values.get(field)
            # Only these known archive omissions may use reconstructed optima.
            if (a is None and kind == 'edge' and key in verified and
                    (key[0], field) in (('T1', 'values'), ('structured', 'val'))):
                a = verified[key][field]
            if a is None or b is None:
                problems.append(f'{key}: missing objective field {field}; old={a!r}, new={b!r}')
            elif a != b:
                problems.append(f'{key}: {field}: old={a!r}, new={b!r}')
    if problems:
        raise ValueError('\n'.join(problems))
    return [(key, before[key][0], after[key][0], before[key][0] / after[key][0])
            for key in sorted(before)]


def smoke_compare(result, kind, reference, verified):
    """Exercise equality and rejection paths using each of the two smoke outputs."""
    rows = compare(reference, result, kind, verified)
    wrong = copy.deepcopy(result)
    if kind == 'edge':
        wrong['edge'][0]['val'] += 1
    else:
        wrong['rows'][0]['Kstar'] += 1
    try:
        compare(reference, wrong, kind, verified)
    except ValueError:
        pass
    else:
        raise ValueError(f'{kind}: comparison accepted a changed optimum')
    wrong = copy.deepcopy(result)
    if kind == 'edge':
        wrong['T1'].pop()
    else:
        wrong['rows'].pop()
    try:
        compare(reference, wrong, kind, verified)
    except ValueError:
        pass
    else:
        raise ValueError(f'{kind}: comparison accepted a missing cell')
    if kind == 'edge':
        for table, field in (('T1', 'values'), ('structured', 'val')):
            wrong = copy.deepcopy(result)
            if table == 'T1':
                wrong[table][0][field][0] += 1
            else:
                wrong[table]['Path'][0][field] += 1
            try:
                compare(reference, wrong, kind, verified)
            except ValueError:
                pass
            else:
                raise ValueError(f'{table}: comparison accepted a changed post-pass optimum')
    return rows


def post_pass(reference, result, smoke):
    """Rebuild omitted edge-table optima, after both timed subprocesses exit.

    Recipes match bench_edge.t1_timing/structured_timing. T1's five trials
    are distinct instances; structured best-of-three repeats one instance.
    """
    from bench_edge import random_tree, path_tree, comb_tree, layered_tree
    from mspit_un import solve_mspit_unu

    verified, optima, problems = {}, [], []

    def solve(tree, K, cell):
        pairs, _ = solve_mspit_unu(tree, K, method='pairs')
        linear, _ = solve_mspit_unu(tree, K, method='linear')
        if pairs != linear:
            problems.append(f'{cell}: pairs={pairs!r}, linear={linear!r}')
        cell['optimum'] = pairs
        optima.append(cell)
        return pairs

    new_cells = cells(result, 'edge')
    for row in reference['T1']:
        if row.get('values') is not None:
            continue
        n, K = row['n'], row['K']
        if K != math.ceil(0.3 * n):
            raise ValueError(f'T1 n={n}, K={K}: cannot replay bench budget recipe')
        if ('T1', n, K, 'avg') not in new_cells:
            continue  # compare() lists missing/extra keys without solving other cells.
        values = []
        for trial in range(1 if smoke else 5):
            seed = 42 + 1000 * n + trial
            values.append(solve(random_tree(n, seed=seed), K,
                                {'table': 'T1', 'n': n, 'K': K, 'trial': trial,
                                 'generator': 'bench_edge.random_tree', 'seed': seed}))
        for statistic in ('avg', 'min', 'max'):
            verified[('T1', n, K, statistic)] = {'values': values}
    factories = {'Path': path_tree, 'Comb': comb_tree,
                 'Layered 4-ary': lambda n: layered_tree(n, 4)}
    for family, rows in reference['structured'].items():
        for row in rows:
            if row.get('val') is not None:
                continue
            if family not in factories:
                raise ValueError(f'structured {family}: no exact bench generator recipe')
            n = row['n']
            key = ('structured', family, n)
            if key not in new_cells:
                continue
            K = math.ceil(0.3 * n)
            value = solve(factories[family](n), K,
                          {'table': 'structured', 'family': family, 'n': n, 'K': K})
            verified[key] = {'val': value}
    if problems:
        raise ValueError('post-pass optimum mismatches:\n' + '\n'.join(problems))
    return verified, optima


def check_summary(reference, kind):
    counts = {}
    for key, (_, values) in cells(reference, kind).items():
        table = key[0] if key[0] != 'structured' else f'structured / {key[1]}'
        check = ('same-session pairs-vs-linear' if any(v is None for v in values.values())
                 else 'stored-value equality')
        counts[table, check] = counts.get((table, check), 0) + 1
    return [(table, check, count) for (table, check), count in counts.items()]


def write_comparison(path, rows, sources, smoke, checks, optima_path):
    with path.open('x', encoding='utf-8') as stream:
        stream.write('# Old times come from a different session and are indicative only.\n\n')
        if smoke:
            stream.write('Smoke: self-comparison of the two tiny outputs; no historical timing claim.\n\n')
        stream.write('Sources: ' + ', '.join(str(p) for p in sources) + '\n\n')
        stream.write('Objective checks (counts are timing cells; T1 avg/min/max share optima):\n\n')
        for table, check, count in checks:
            stream.write(f'- {table}: {check}; {count} timing cells.\n')
        stream.write(f'\nPost-pass optima: {optima_path}\n'
                     'The post-pass runs in this process after both bench subprocesses exit; '
                     'it does not change timed work.\n\n')
        stream.write('Ratio = old / new (greater than 1 means faster).\n\n')
        stream.write('| Cell | Old seconds | New seconds | Old/new |\n|---|---:|---:|---:|\n')
        for key, old, new, ratio in rows:
            stream.write(f'| {key} | {old:.9g} | {new:.9g} | {ratio:.6g} |\n')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--method', choices=METHODS, default='linear')
    parser.add_argument('--tag', type=checked_tag)
    parser.add_argument('--smoke', action='store_true')
    args = parser.parse_args()
    tag = args.tag or datetime.now().strftime('%Y%m%d')
    root = HERE / ('_smoke_out' if args.smoke else 'results')
    edge_path = root / f'edge-bench-{args.method}-{tag}.json'
    mc_path = root / f'mc-bench-{args.method}-{tag}.json'
    report_path = root / f'rerun-{args.method}-{tag}-compare.md'
    optima_path = root / f'rerun-{args.method}-{tag}-optima.json'
    targets = (edge_path, mc_path, report_path, optima_path)
    references = (HERE / 'results' / 'edge-bench-20261017.json',
                  HERE / 'results' / 'mc-bench-20261017.json')
    env = os.environ.copy()
    # test_linear_merge explicitly asserts DEFAULT_METHOD == 'pairs'.
    test_env = env.copy()
    test_env.pop('MSPIT_METHOD', None)
    subprocess.run([sys.executable, '-B', 'test_linear_merge.py'], cwd=HERE,
                   env=test_env, check=True, timeout=10)
    env['MSPIT_METHOD'] = args.method
    subprocess.run([sys.executable, '-B', 'test_basic.py'], cwd=HERE,
                   env=env, check=True, timeout=10)
    for path in targets:
        if path.exists():
            raise FileExistsError(f'refusing existing output: {path}')
    if args.smoke:
        # Own only a newly created folder; never delete pre-existing user files.
        root.mkdir(exist_ok=False)
    else:
        if not root.is_dir():
            raise FileNotFoundError(root)
    try:
        for script, output in (('bench_edge.py', edge_path), ('bench_mc.py', mc_path)):
            command = [sys.executable, '-B', script, '--output', str(output)]
            if args.smoke:
                command.append('--smoke')
            subprocess.run(command, cwd=HERE, env=env, check=True,
                           timeout=3 if args.smoke else None)
            read_result(output, args.method)
        new_edge, new_mc = (read_result(path, args.method) for path in (edge_path, mc_path))
        if args.smoke:
            old_edge, old_mc = copy.deepcopy(new_edge), copy.deepcopy(new_mc)
            # Exercise the same omissions as the files of record, on smoke cells.
            for row in old_edge['T1']:
                row.pop('values')
            for family_rows in old_edge['structured'].values():
                for row in family_rows:
                    row.pop('val')
        else:
            old_edge, old_mc = (read_result(path) for path in references)
        verified, optima = post_pass(old_edge, new_edge, args.smoke)
        rows, checks = [], []
        for kind, old, new in (('edge', old_edge, new_edge), ('mc', old_mc, new_mc)):
            rows.extend(smoke_compare(new, kind, old, verified) if args.smoke else
                        compare(old, new, kind, verified))
            checks.extend(check_summary(old, kind))
        with optima_path.open('x', encoding='utf-8') as stream:
            json.dump({'checks': 'same-session pairs-vs-linear', 'smoke': args.smoke,
                       'cells': optima}, stream, indent=2)
        write_comparison(report_path, rows, (edge_path, mc_path) if args.smoke else references,
                         args.smoke, checks, optima_path)
        print(f'PASS: {len(rows)} timing cells; exact values and cell keys matched', flush=True)
        print(f'Post-pass: {len(optima)} instance optima; pairs == linear', flush=True)
        for path in targets:
            print(path, flush=True)
    finally:
        if args.smoke:
            if root.resolve() != HERE / '_smoke_out':
                raise ValueError(f'refusing cleanup outside the smoke folder: {root}')
            shutil.rmtree(root)
            print(f'Smoke outputs removed: {root}', flush=True)


if __name__ == '__main__':
    try:
        main()
    except (OSError, ValueError, KeyError, TypeError, subprocess.SubprocessError) as error:
        print(f'ABORT: {error}', file=sys.stderr)
        sys.exit(1)
