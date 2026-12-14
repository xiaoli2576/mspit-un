# MSPIT-UNu / MCSPIT-UNu

## Overview

Given a rooted tree T = (V, E, w) with nonnegative edge weights w(e) and upgraded weights u(e) >= w(e), upgrading a node v replaces w(e) with u(e) on every edge e leaving v (Equation (1)). Under unit node costs, the problem (MSPIT-UN_u) (Equation (2)) chooses a set S of at most K nodes to maximize the shortest root-to-leaf distance, and the minimum-cost problem (MCSPIT-UN_u) (Equation (3)) chooses the fewest nodes K* so that every root-to-leaf distance is at least a given threshold D. This repository implements the O(nK) dynamic program (Algorithm 1, Theorems 1-4), the O(nK*) budget-doubling algorithm (Algorithm 2, Theorem 5), the linear-time edge-to-node subdivision for the unit-Hamming edge-upgrading problem (Proposition 7, Corollary 10), brute-force verifiers, and the Section 5.1-5.2 numerical experiments.

## Requirements and Hardware

- **Software**: Python 3 standard library only for all paper algorithms, tests, and benchmarks (`rerun_linear.py` also invokes `git` for metadata). Python 3.12.6 was used for the archived paper runs and acceptance tests; lower Python 3 versions were not tested.
- **Optional dependency**: `scipy` (`scipy.optimize.linprog`) is required only by the auxiliary non-unit-cost prototype `weighted_node_costs.py`.
- **Paper run hardware**: Intel Core i9-14900HX, Windows 11.

## Tracked Files

| File | Status | Description |
|------|--------|-------------|
| `.gitignore` | Config | Ignores `__pycache__/` and `*.pyc` |
| `LICENSE` | Docs | MIT License |
| `README.md` | Docs | Repository overview, reproduction commands, file index, and citation |
| `tree.py` | Core | Rooted tree structure, `Layer`, `V*`, `CD`, `CA`, and ordered chains (Definitions 1-2, Theorem 1) |
| `mspit_un.py` | Core | Algorithm 1 DP for (MSPIT-UN_u); supports `pairs` (default, O(nK)), `linear` (Theorem 4 two-pointer merge, O(nK)), `kk` (O(nK^2)), and `v1` |
| `mcspit_un.py` | Core | (MCSPIT-UN_u) solvers: Algorithm 2 doubling (`solve_mcspit_unu_doubling`, O(nK*), Theorem 5), one run at K = n (`solve_mcspit_unu_oneshot`, O(n^2)), and earlier binary search (`solve_mcspit_unu`) |
| `brute.py` | Verification | Exhaustive subset enumeration for small trees under Equation (1) |
| `example.py` | Verification | Reproduces the worked example of Figure 1 and Section 5.1 (F(T_{v1}, 1) = 13, S = {v1}) and checks all 18 g-cells and 33 f-cells (Table 1) |
| `experiments.py` | Shared / Historical CLI | Tree generators (`random_tree`, `path_tree`, `star_tree`, `comb_tree`, `layered_tree`) used by Section 5.2 benchmarks; standalone CLI is historical |
| `paper_tables.py` | Verification / Auxiliary CLI | Provides `collect_cells` imported by `example.py`; standalone CLI is auxiliary |
| `bench_edge.py` | Paper (Section 5.2) | Small-tree brute-force validation (300 trees, n <= 12), Table 2 node-model timings, Table 3 edge-model comparison (Proposition 7 vs Lei et al.), and `mc` timings |
| `bench_mc.py` | Paper (Section 5.2) | Controlled (MCSPIT-UN_u) benchmark comparing Algorithm 2 doubling against one DP run at K = n (`Random`, `Binary-rand`, `Binary-unit`) |
| `rerun_linear.py` | Paper (Section 5.2) | Runs unit tests, `bench_edge.py`, `bench_mc.py`, and post-pass optimum checks under a user-supplied `--tag` |
| `test_basic.py` | Tests | 16 unit and MCSPIT/MSPIT checks, including 100 random-tree brute-force trials (n in 3..11) |
| `test_linear_merge.py` | Tests | Fixed-seed checks of `linear` vs `pairs`, `kk`, and brute force (416 cases, 66,192 table invariant checks, 146 brute-force cases for n <= 12) |
| `bench_onk.py` | Historical | Earlier timing benchmark comparing `v1`, `kk`, `pairs`, and bisection vs one-shot MCSPIT |
| `verify_onk.py` | Auxiliary | Randomized brute-force and DP-table comparison across `v1`, `kk`, and `pairs` |
| `gen_latex_tables.py` | Historical | Auxiliary LaTeX exporter for the earlier `results/experiments-*.json` schema |
| `weighted_node_costs.py` | Auxiliary | Separate research prototype for non-unit node costs (budget DP, value DP, FPTAS, node-l1 LP via `scipy`) |
| `weighted_node_costs_checks.py` | Auxiliary | Extra randomized checks for `weighted_node_costs.py` |
| `results/` | Archives | Archived JSON and log outputs (`*-linear-20261112.*` hold the paper's Section 5.2 numbers; `*-20261017.*` and earlier files are prior archives) |

## Quick Usage

By default `DEFAULT_METHOD` in `mspit_un.py` is `'pairs'` (an O(nK) implementation using size-capped loops). To select the linear-time two-pointer merge from the proof of Theorem 4, pass `method='linear'` or set `MSPIT_METHOD=linear` in the environment.

```python
from tree import Tree
from mspit_un import solve_mspit_unu
from mcspit_un import solve_mcspit_unu_doubling

n = 5
adj = [[] for _ in range(n)]
def add_edge(u, v, w, uw):
    adj[u].append((v, w, uw))
    adj[v].append((u, w, uw))

add_edge(0, 1, 2, 8)
add_edge(0, 2, 3, 7)
add_edge(1, 3, 4, 9)
add_edge(1, 4, 5, 10)

t = Tree(n=n, adj=adj, root=0)
opt_val, S = solve_mspit_unu(t, 2, method='linear')
k_star, mc_val, mc_S = solve_mcspit_unu_doubling(t, 7.0, method='linear')
```

## Tests

```powershell
python -B test_basic.py
python -B test_linear_merge.py
```

## Reproducing the Paper

Run these commands from the repository root (PowerShell syntax; in a POSIX shell use `export MSPIT_METHOD=linear`). Use a fresh `--tag` so existing archive files under `results/` are not overwritten.

```powershell
$env:MSPIT_METHOD = 'linear'
python -B -c "from bench_edge import validate; print(validate())"
python -B example.py
python -B rerun_linear.py --method linear --tag <new-tag>
```

What each step verifies and which archives store the paper's numbers:

- **Small-tree validation (`bench_edge.validate()`)**: checks 300 random trees with n <= 12 across 2,404 node instances, 2,404 edge instances (Lei et al. DP, Algorithm 1 on the subdivided tree of Proposition 7, and edge brute force), and 1,500 minimum-cost instances (Algorithm 2 doubling, one-run at K = n, and brute force).
- **Worked example (`example.py`)**: verifies Figure 1 and Section 5.1 (F(T_{v1}, 1) = 13.0, S = {v1}) against brute force and checks all 18 g-cells and 33 f-cells (Table 1) without writing files.
- **Tables 2-3 and minimum-cost timings (`rerun_linear.py`)**: executes `test_linear_merge.py` (with `MSPIT_METHOD` unset), `test_basic.py`, `bench_edge.py`, `bench_mc.py`, and post-pass checks across 397 timing cells and 45 optima.
- **Paper result archives**:
  - `results/edge-bench-linear-20261112.json`: validation counts, Table 2 (`T1` and `structured`), and Table 3 (`edge`).
  - `results/mc-bench-linear-20261112.json`: Section 5.2 minimum-cost paragraph (`Random` and `Binary-unit` rows, medians of 5 runs per row).
  - `results/rerun-linear-20261112-console.log`, `results/rerun-linear-20261112-compare.md`, `results/rerun-linear-20261112-optima.json`: run log, cell comparison, and post-pass optima.
  - Earlier archives (`results/edge-bench-20261017.*`, `results/mc-bench-20261017.*`, `results/onk-bench-20261016.*`, `results/experiments-20260705-224338.json`, `results/experiments-run.log`, and `results/example_tables.json`) are kept for historical record.

## Citation

Qiao Zhang, Xiao Li, Xiucui Guan, and Panos M. Pardalos, "Maximum Shortest Path Interdiction Problem by Upgrading Nodes on Trees under Unit Cost," submitted to *Optimization Letters*.

## License

MIT License; see `LICENSE`.
