r"""
tree.py -- Tree data structure for MSPIT-UNu / MCSPIT-UNu.

Terminology follows Section 3.1 (Definitions 1 and 2):
  Layer(v)       = 1 + |V* cap V(P_{v1,v})|, i.e. Layer(v1) = 1 and
                   Layer(v) = Layer(parent(v)) + [deg(v) > 2]
  V*             = {v in V \ {v1} | deg(v) > 2}
  CD(v_bar)      = critical descendants of v_bar in V* U {v1}
  CA(v)          = critical ancestor of v
  chain chi_v    = path P_{CA(v), v}
  T^{1:q}_v      = union of the first q branches of v
"""

from collections import deque


class Tree:
    """
    Rooted edge-weighted tree.

    Parameters:
      n    : number of nodes (0..n-1 internally; v1 == node 0)
      adj  : adjacency list adj[u] = list of (v, w_uv, u_uv) with
             original weight w_uv and upgraded weight u_uv >= w_uv
             (undirected representation)
      root : index of root (default 0)
    """

    def __init__(self, n, adj, root=0):
        self.n = n
        self.adj = adj          # adj[u] = [(v, w, u_weight), ...]
        self.root = root

        self.parent = [None] * n       # parent[v] = (p, w, u_weight) or None
        self.children = [[] for _ in range(n)]  # children[v] = [(c, w, u_weight)]
        self.degree = [0] * n
        self.layer = [0] * n
        self.is_leaf = [False] * n
        self.Vstar = []                # nodes with deg > 2, excluding root
        self.branching = []            # V* U {root}
        self.CD = {}                   # CD[v] = [list of critical descendants]
        self.CA = {}                   # CA[v] = critical ancestor of v
        self.chains = {}               # chains[v] = Chain object for v in V* U Y

        self._build()

    def _build(self):
        """BFS from root: compute parent/children, degrees, layers, CD, chains."""
        root = self.root
        n = self.n

        visited = [False] * n
        visited[root] = True
        queue = deque([root])
        bfs_order = []

        while queue:
            u = queue.popleft()
            bfs_order.append(u)
            for (v, w, uw) in self.adj[u]:
                if not visited[v]:
                    visited[v] = True
                    self.parent[v] = (u, w, uw)
                    self.children[u].append((v, w, uw))
                    queue.append(v)

        for u in range(n):
            self.degree[u] = len(self.adj[u])

        # Section 3.1 uses undirected degree len(adj[u]) for Layer.

        # BFS order ensures parent[u] already has its layer.
        self.layer[root] = 1
        for u in bfs_order[1:]:
            p = self.parent[u][0]
            if self.degree[u] <= 2:
                self.layer[u] = self.layer[p]
            else:
                self.layer[u] = self.layer[p] + 1

        for u in range(n):
            if u != root and len(self.children[u]) == 0:
                self.is_leaf[u] = True

        self.Vstar = [u for u in range(n)
                      if u != root and self.degree[u] > 2]
        self.branching = [root] + self.Vstar  # V* U {v1}

        # Definition 1: for v_bar in V* U {v1}, CD(v_bar) holds v on a
        # path below v_bar with v in V* and Layer(v) = Layer(v_bar) + 1,
        # or v in Y with Layer(v) = Layer(v_bar).

        for vbar in self.branching:
            self.CD[vbar] = []

        branching_set = set(self.branching)
        self._branching_set = branching_set   # built once; reused by _find_ca

        for v in range(n):
            if v == root:
                continue
            if self.is_leaf[v] or v in branching_set:
                ca = self._find_ca(v)
                self.CA[v] = ca
                if ca is not None:
                    self.CD[ca].append(v)

        # Build chains chi_v = P_{CA(v), v} for v in V* U Y.
        for v in range(n):
            if v == root:
                continue
            if self.is_leaf[v] or v in branching_set:
                self.chains[v] = self._build_chain(v)

    def _find_ca(self, v):
        """
        Walk up the tree from v to find the critical ancestor of v.

        Definition 1:
          - if v in V*: CA(v) is the nearest ancestor u_bar in V* U {v1}
                        with Layer(u_bar) = Layer(v) - 1
          - if v in Y:  CA(v) is the nearest ancestor u_bar in V* U {v1}
                        with Layer(u_bar) = Layer(v)
        """
        root = self.root
        branching_set = self._branching_set
        is_vstar = (v in branching_set and v != root)
        is_leaf = self.is_leaf[v]

        target_layer = self.layer[v] - 1 if is_vstar else self.layer[v]

        cur = self.parent[v][0]
        while cur is not None:
            if cur in branching_set and self.layer[cur] == target_layer:
                return cur
            if cur == root:
                break
            cur = self.parent[cur][0]
        return root

    def _build_chain(self, v):
        """
        Build the chain chi_v = path from CA(v) to v.

        edges[0] is CA(v)'s outgoing edge (fixed); interior edges edges[1:]
        are sorted by Dw descending (Theorem 1).
        """
        ca = self.CA[v]
        path_nodes = []   # nodes from v up to ca (inclusive)
        cur = v
        while cur != ca:
            path_nodes.append(cur)
            cur = self.parent[cur][0]
        path_nodes.append(ca)
        path_nodes.reverse()  # now: ca, ..., v

        edges = []
        for i in range(len(path_nodes) - 1):
            par = path_nodes[i]
            child = path_nodes[i + 1]
            # O(1) edge lookup via parent pointer.
            _, w, uw = self.parent[child]
            edges.append((par, child, w, uw))

        # Theorem 1: edges[0] (CA's outgoing edge) stays fixed at position 0;
        # interior edges (degree-2 nodes) are sorted by Dw descending.
        if len(edges) > 1:
            ca_edge = edges[0]          # fixed: CA's outgoing edge
            int_edges = edges[1:]       # intermediate edges (degree-2 nodes)
            int_edges.sort(key=lambda e: (e[3] - e[2]), reverse=True)
            edges = [ca_edge] + int_edges

        return Chain(ca=ca, tip=v, edges=edges)

    def internal_count(self, node_set):
        """Count non-leaf nodes: |V(substructure)| - |Y cap V(substructure)|."""
        return sum(1 for v in node_set if not self.is_leaf[v])

    def __repr__(self):
        lines = [f"Tree(n={self.n}, root={self.root})"]
        lines.append(f"  Layers: {self.layer}")
        lines.append(f"  V*:     {self.Vstar}")
        lines.append(f"  CD:     {self.CD}")
        return "\n".join(lines)


class Chain:
    """
    Represents a chain chi_v in the tree (Definition 1).

    Attributes:
      ca    : critical ancestor (top of chain)
      tip   : bottom of chain (v in V* U Y)
      edges : list of (parent, child, w, u_weight), with edges[0] fixed at CA
              and edges[1:] sorted by Dw descending (Theorem 1)
      beta  : number of edges in the chain
      w_sum : sum of original weights w
      delta : Dw values [Dw(CA's edge), sorted Dw of interior edges]
    """

    def __init__(self, ca, tip, edges):
        self.ca = ca
        self.tip = tip
        self.edges = edges          # edges[0] fixed; edges[1:] sorted by Dw desc
        self.beta = len(edges)
        self.w_sum = sum(e[2] for e in edges)
        self.delta = [e[3] - e[2] for e in edges]  # Dw values matching edges

    def __repr__(self):
        return (f"Chain(ca={self.ca}, tip={self.tip}, β={self.beta}, "
                f"w_sum={self.w_sum}, δ={self.delta})")
