"""
brute.py -- Brute-force verifier for MSPIT-UNu.

Enumerates all subsets S <= V with |S| <= K, computes the minimum
root-to-leaf distance under Equation (1), and returns the maximum:
edge e = (parent, child) gets weight u(e) iff parent in S.
"""

from itertools import combinations
from tree import Tree


def compute_path_length(tree: Tree, leaf: int, S: set) -> float:
    """
    Compute the root-to-leaf path length for the given leaf under
    the upgrade set S.

    Edge (parent -> child) gets u(e) iff parent in S.
    """
    total = 0.0
    cur = leaf
    while tree.parent[cur] is not None:
        p, w, uw = tree.parent[cur]
        if p in S:
            total += uw
        else:
            total += w
        cur = p
    return total


def brute_force(tree: Tree, K: int):
    """Brute-force solve MSPIT-UNu; returns (opt_value, S)."""
    leaves = [v for v in range(tree.n) if tree.is_leaf[v]]
    nodes = list(range(tree.n))

    best_val = float('-inf')
    best_S = set()

    for k in range(0, K + 1):
        for S_tuple in combinations(nodes, k):
            S = set(S_tuple)
            min_dist = min(compute_path_length(tree, leaf, S)
                           for leaf in leaves)
            if min_dist > best_val:
                best_val = min_dist
                best_S = S

    return best_val, best_S


def min_path_length(tree: Tree, S: set) -> float:
    """Return min root-leaf distance for a given upgrade set S."""
    leaves = [v for v in range(tree.n) if tree.is_leaf[v]]
    return min(compute_path_length(tree, leaf, S) for leaf in leaves)


if __name__ == "__main__":
    n = 3
    adj = [[] for _ in range(n)]
    adj[0].append((1, 2, 5))
    adj[1].append((0, 2, 5))
    adj[1].append((2, 3, 7))
    adj[2].append((1, 3, 7))

    t = Tree(n=n, adj=adj, root=0)

    val, S = brute_force(t, 1)
    print(f"Simple path tree K=1: val={val}, S={S}")
    # Upgrading v2 (index 1) raises (v2, v3) to 7, giving path length 2 + 7 = 9.
    assert abs(val - 9) < 1e-9, f"Expected 9, got {val}"
    assert S == {1}, f"Expected {{1}}, got {S}"
    print("PASS")
