# ===============================
# Kruskal’s Algorithm in Python
# ===============================

class DisjointSet:
    """Union-Find Data Structure to detect cycles efficiently."""
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n  # used for union by rank optimization

    def find(self, x):
        """Find the representative (root) of set containing x."""
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])  # path compression
        return self.parent[x]

    def union(self, x, y):
        """Union of two sets by rank."""
        
        rootX = self.find(x)
        rootY = self.find(y)
        if rootX == rootY:
            return False  # already in same set (cycle)
        if self.rank[rootX] < self.rank[rootY]:
            self.parent[rootX] = rootY
        elif self.rank[rootX] > self.rank[rootY]:
            self.parent[rootY] = rootX
        else:
            self.parent[rootY] = rootX
            self.rank[rootX] += 1
        return True


def kruskal(n, edges):
    """
    Kruskal's Algorithm to find Minimum Spanning Tree (MST).
    n      : number of vertices
    edges  : list of tuples (weight, u, v)
    """
    edges.sort()  # sort edges by weight
    dsu = DisjointSet(n)
    mst = []  # store MST edges
    total_weight = 0

    for w, u, v in edges:
        if dsu.union(u, v):  # if adding edge doesn't form a cycle
            mst.append((u, v, w))
            total_weight += w

    return mst, total_weight


# Example usage
edges = [
    (10, 0, 1),
    (6, 0, 2),
    (5, 0, 3),
    (15, 1, 3),
    (4, 2, 3)
]

mst, weight = kruskal(4, edges)
print("Edges in MST:", mst)
print("Total Weight:", weight)
