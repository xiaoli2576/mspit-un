"""
example.py -- Reproduce the worked example from the paper (Figure 1, Table 1, Section 5.1).

Tree structure (Figure 1):
  V = {v1, v2, ..., v10}  (indexed 0..9 internally)
  E = {e2, ..., e10}      (9 edges for 10-node tree)

  Map v_i -> index i - 1 (v1 = 0, v2 = 1, ..., v10 = 9).

Edge weights (w, u = 10 for all edges):
  e2  = (v1, v2):  w=6, u=10
  e3  = (v2, v3):  w=7, u=10
  e4  = (v2, v4):  w=4, u=10
  e5  = (v1, v5):  w=1, u=10
  e6  = (v5, v6):  w=8, u=10
  e7  = (v1, v7):  w=4, u=10
  e8  = (v7, v8):  w=3, u=10
  e9  = (v7, v9):  w=4, u=10
  e10 = (v9, v10): w=5, u=10

  Leaves: v3, v4, v6, v8, v10
  K = 1

Expected result:
  F(T_{v1}, 1) = 13, S = {v1}

Also runs paper_tables.collect_cells to check every g- and f-cell
(including Table 1) against independent brute-force enumeration.
"""

import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

from tree import Tree
from mspit_un import solve_mspit_unu, NEG_INF


def build_example1():
    """
    Build the 10-node tree from Figure 1 (0-indexed: v1=0, ..., v10=9).
    """
    n = 10
    adj = [[] for _ in range(n)]

    def add_edge(u, v, w, uw=10):
        adj[u].append((v, w, uw))
        adj[v].append((u, w, uw))

    add_edge(0, 1, 6)
    add_edge(1, 2, 7)
    add_edge(1, 3, 4)
    add_edge(0, 4, 1)
    add_edge(4, 5, 8)
    add_edge(0, 6, 4)
    add_edge(6, 7, 3)
    add_edge(6, 8, 4)
    add_edge(8, 9, 5)

    return Tree(n=n, adj=adj, root=0)


def run_example1():
    """Run Example 1 and verify results."""
    print("="*70)
    print("EXAMPLE 1 -- 10-node tree, K=1")
    print("Expected: F(T_{v1}, 1) = 13, S = {v1}")
    print("="*70)

    tree = build_example1()

    print("\nTree structure:")
    print(f"  n={tree.n}, root=v1 (index 0)")
    print(f"  Layers: {[f'v{i+1}:{tree.layer[i]}' for i in range(10)]}")
    print(f"  V* = {{v: v in V* (deg>2, not root)}} = "
          f"{[f'v{v+1}' for v in tree.Vstar]}")
    print(f"  Branching nodes V* union {{v1}} = "
          f"{[f'v{v+1}' for v in tree.branching]}")
    print(f"  CD(v1) = {[f'v{v+1}' for v in tree.CD[0]]}")
    print(f"  CD(v2) = {[f'v{v+1}' for v in tree.CD[1]]}")
    print(f"  CD(v7) = {[f'v{v+1}' for v in tree.CD[6]]}")

    print("\nChains:")
    for v_h, chain in sorted(tree.chains.items()):
        print(f"  chi_v{v_h+1}: CA=v{chain.ca+1}, tip=v{v_h+1}, "
              f"beta={chain.beta}, w_sum={chain.w_sum}, delta={chain.delta}")

    K = 1
    opt, S = solve_mspit_unu(tree, K)

    S_names = sorted([f'v{v+1}' for v in S])
    print(f"\nResult: F(T_{{v1}}, {K}) = {opt}")
    print(f"        S = {{{', '.join(S_names)}}}")

    passed = True
    if abs(opt - 13) < 1e-9:
        print("  PASS: Optimal value matches: 13")
    else:
        print(f"  FAIL: Expected 13, got {opt}")
        passed = False

    if S == {0}:
        print("  PASS: Optimal set matches: {v1}")
    else:
        print(f"  FAIL: Expected {{v1}} (index 0), got {S}")
        passed = False

    from brute import brute_force
    bf_opt, bf_S = brute_force(tree, K)
    print(f"\nBrute-force check: F={bf_opt}, S={{{', '.join(f'v{v+1}' for v in sorted(bf_S))}}}")
    if abs(bf_opt - opt) < 1e-9:
        print("  PASS: Brute force agrees with DP")
    else:
        print(f"  FAIL: Brute force disagrees: BF={bf_opt}, DP={opt}")
        passed = False

    print("\n" + ("PASS" if passed else "FAIL"))
    return passed


def main():
    print("\n" + "="*70)
    print("REPRODUCING THE WORKED EXAMPLE FROM THE PAPER")
    print("="*70)

    passed = run_example1()

    # Check every g- and f-cell against independent brute force.
    from paper_tables import collect_cells
    tree = build_example1()
    opt, S_opt, g_rows, f_rows, failures = collect_cells(tree, 1)
    print("\nPer-cell table verification (paper_tables.py):")
    print(f"  g-cells: {sum(r['ok'] for r in g_rows)}/{len(g_rows)} verified")
    print(f"  f-cells: {sum(r['ok'] for r in f_rows)}/{len(f_rows)} verified")
    if failures:
        for msg in failures:
            print("  FAIL " + msg)
        passed = False

    return passed


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
