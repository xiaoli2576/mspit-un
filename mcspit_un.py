"""
mcspit_un.py -- MCSPIT-UNu solvers: budget doubling (Algorithm 2, Theorem 5),
one DP run at K=n, and earlier binary search.

Problem (Equation (3)): given rooted tree T=(V,E,w), upgraded weights
u(e) >= w(e), and threshold D > 0, find the minimum number of nodes to
upgrade so that every root-to-leaf distance is at least D.
"""

from mspit_un import DEFAULT_METHOD, solve_mspit_unu
from tree import Tree


def _shortest_root_leaf_upgraded(tree: Tree):
    """F(T, n): shortest root-leaf distance with every edge at its upgraded
    weight u.  O(n) iterative DFS over tree.children."""
    best = float('inf')
    stack = [(tree.root, 0)]
    while stack:
        v, d = stack.pop()
        if not tree.children[v]:
            best = min(best, d)
            continue
        for (c, w, u) in tree.children[v]:
            stack.append((c, d + u))
    return best


def solve_mcspit_unu(tree: Tree, D: float):
    """
    Solve MCSPIT-UNu by binary search over K in [0, n] (O(n^2 log n) with
    the O(nK) DP). Returns (K_star, opt_value, S), or (None, None, None) if
    infeasible.
    """
    n = tree.n

    val_n, S_n = solve_mspit_unu(tree, n)
    if val_n < D:
        return None, None, None

    val0, S0 = solve_mspit_unu(tree, 0)
    if val0 >= D:
        return 0, val0, S0

    k1, k2 = 0, n

    while k2 != k1 + 1:
        k = (k1 + k2 + 1) // 2   # ceiling((k1+k2)/2)
        val, S = solve_mspit_unu(tree, k)

        if val < D:
            k1 = k
        else:
            # A feasible budget, including an exact match, may not be minimum.
            k2 = k

    # Recover an optimal witness set at minimum feasible budget k2.
    val, S = solve_mspit_unu(tree, k2)
    return k2, val, S


def solve_mcspit_unu_oneshot(tree: Tree, D: float, method=DEFAULT_METHOD):
    """MCSPIT-UNu via one DP run at K=n (all F(T,k) in O(n^2) time), plus
    one run at K* for witness reconstruction. Infeasibility is rejected first
    in O(n) time."""
    from mspit_un import root_profile
    if _shortest_root_leaf_upgraded(tree) < D:
        return None, None, None
    prof = root_profile(tree, tree.n, method=method)
    k_star = next(k for k, val in enumerate(prof) if val >= D)
    val, S = solve_mspit_unu(tree, k_star, method=method)
    return k_star, val, S


def solve_mcspit_unu_doubling(tree: Tree, D: float, method=DEFAULT_METHOD):
    """MCSPIT-UNu by budget doubling (Algorithm 2, Theorem 5): run Algorithm 1
    with K = 1, 2, 4, ... (capped at n) until F(T, K) >= D, then reconstruct
    a witness at K*. Time O(nK*) for K* >= 1, and O(n) when K* = 0 or infeasible."""
    from mspit_un import root_profile
    n = tree.n
    # O(n) infeasibility check: D is reachable iff F(T, n) >= D.
    if _shortest_root_leaf_upgraded(tree) < D:
        return None, None, None
    K = 1
    while True:
        prof = root_profile(tree, K, method=method)
        hit = next((k for k, val in enumerate(prof) if val >= D), None)
        if hit is not None:
            val, S = solve_mspit_unu(tree, hit, method=method)
            return hit, val, S
        # The profile saturates once K exceeds the number of useful upgrades.
        if K >= n or len(prof) <= K:
            return None, None, None
        K = min(2 * K, n)
