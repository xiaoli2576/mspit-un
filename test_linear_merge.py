"""Fixed-seed smoke checks; run with python -B test_linear_merge.py."""

import random
import sys
from collections import defaultdict
from time import perf_counter

from brute import brute_force, min_path_length
from mspit_un import NEG_INF, root_profile, solve_mspit_unu
from tree import Tree


SHAPES = ('path', 'star', 'comb', 'balanced', 'recursive')
SIZES = (2, 3, 5, 8, 12, 20, 30, 40)


def make_tree(shape, n, seed):
    rng = random.Random(seed)
    adj = [[] for _ in range(n)]
    for child in range(1, n):
        if shape == 'path':
            parent = child - 1
        elif shape == 'star':
            parent = 0
        elif shape == 'comb':
            # Even labels form the spine, odd labels its pendant leaves.
            parent = max(0, child - 2) if child % 2 == 0 else child - 1
        elif shape == 'balanced':
            parent = (child - 1) // 2
        else:
            assert shape == 'recursive'
            parent = rng.randrange(child)
        w = rng.randint(1, 20)
        u = w + rng.randint(0, 10)
        adj[parent].append((child, w, u))
        adj[child].append((parent, w, u))
    return Tree(n, adj, root=0)


def cases():
    for shape in SHAPES:
        for n in SIZES:
            seed = 20261112 + 97 * n + SHAPES.index(shape)
            tree = make_tree(shape, n, seed)
            nonleaves = sum(not leaf for leaf in tree.is_leaf)
            for K in range(nonleaves + 3):
                yield shape, tree, K


def check_tables(tree, K, tables, method):
    """Check real branch/running tables, including all merge inputs/outputs."""
    count = 0
    for name in ('fqq', 'f1q'):
        groups = defaultdict(dict)
        for (v, q, eps, k), value in tables[name].items():
            groups[v, q][eps, k] = value
        for (v, q), cells in groups.items():
            length = 1 + max(k for eps, k in cells)
            for eps in (0, 1):
                values = [cells.get((eps, k), NEG_INF) for k in range(length)]
                finite = [k for k, value in enumerate(values) if value != NEG_INF]
                context = (f'{method}, tree={tree.adj}, K={K}, '
                           f'{name}[{v},{q},{eps}]={values}')
                contiguous = (finite == list(range(eps, finite[-1] + 1))
                              if finite else eps >= length)
                assert contiguous, context
                assert all(values[a] <= values[b]
                           for a, b in zip(finite, finite[1:])), context
                count += 1
    return count


def test_values_solutions_and_invariants():
    count = total = 0
    for shape, tree, K in cases():
        results = {}
        profiles = {}
        for method in ('pairs', 'kk', 'linear'):
            results[method] = solve_mspit_unu(tree, K, return_tables=True,
                                             method=method)
            profiles[method] = root_profile(tree, K, method=method)
            count += check_tables(tree, K, results[method][2], method)
        context = f'{shape}, n={tree.n}, K={K}'
        value, S, tables = results['linear']
        for method in ('pairs', 'kk'):
            assert value == results[method][0], context
            assert profiles['linear'] == profiles[method], context
            for name in ('fqq', 'f1q', 'Fqq', 'F1q'):
                assert tables[name] == results[method][2][name], (context, name)
        assert len(S) <= K, (context, S)
        assert all(not tree.is_leaf[v] for v in S), (context, S)
        assert min_path_length(tree, S) == value, (context, value, S)
        total += 1
    print(f'PASS: values/profiles/cells/solutions on {total} cases; '
          f'0 mismatches; invariants on {count} real tables')


def test_brute_force_agreement():
    total = 0
    for shape, tree, K in cases():
        if tree.n > 12:
            continue
        value, _ = solve_mspit_unu(tree, K, method='linear')
        expected, _ = brute_force(tree, K)
        assert value == expected, (shape, tree.adj, K, value, expected)
        total += 1
    print(f'PASS: brute force on {total} cases (n <= 12)')


def test_default_and_example():
    from example import build_example1
    from mspit_un import DEFAULT_METHOD

    assert DEFAULT_METHOD == 'pairs'
    tree = build_example1()
    assert solve_mspit_unu(tree, 1) == solve_mspit_unu(tree, 1, method='pairs')
    value, S = solve_mspit_unu(tree, 1, method='linear')
    assert value == 13 and S == {0}, (value, S)
    print(f'PASS: default unchanged; Example 1 linear: value={value}, S={S} (v1)')


def test_timing_sanity():
    # Single runs only. These capped loops visit a few million pairs at most;
    # both shapes are expected to finish comfortably below five seconds each.
    for shape in ('balanced', 'comb'):
        tree = make_tree(shape, 2047, 20261112)
        results = {}
        times = {}
        for method in ('pairs', 'linear'):
            start = perf_counter()
            results[method] = solve_mspit_unu(tree, 614, method=method)
            times[method] = perf_counter() - start
        assert results['pairs'][0] == results['linear'][0], shape
        value, S = results['linear']
        assert len(S) <= 614 and all(not tree.is_leaf[v] for v in S), shape
        assert min_path_length(tree, S) == value, shape
        print(f"sanity only: {shape}, n=2047, K=614, "
              f"pairs={times['pairs']:.6f}s, linear={times['linear']:.6f}s")


def run_all():
    tests = [test_values_solutions_and_invariants, test_brute_force_agreement,
             test_default_and_example, test_timing_sanity]
    for test_fn in tests:
        try:
            test_fn()
        except Exception as error:
            print(f'FAIL: {test_fn.__name__}: {error}')
            return False  # Stop immediately on an invariant counterexample.
    print(f'Results: {len(tests)}/{len(tests)} tests passed, 0 failed')
    return True


if __name__ == '__main__':
    sys.exit(0 if run_all() else 1)
