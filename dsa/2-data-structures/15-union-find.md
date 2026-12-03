# 15 Union-Find (Disjoint Set Union)
Status: `new`

## Objectives
- **Objective 1: count groups** formed by merges.
- **Objective 2: answer "same group?"** queries.
- **Objective 3: merge groups with shared attributes**, such as accounts or names.

```
Union-Find
├── Obj 1: count groups      → start at n, subtract one per successful union
├── Obj 2: same group?       → find(a) == find(b)
└── Obj 3: merge by key      → union items that share an attribute
```

| # | Canonical use | Objective |
|---|---|---|
| 1 | Number of Provinces (547) | 1 |
| 2 | Redundant Connection (684) | 2 |
| 3 | Accounts Merge (721) | 3 |

## Triggers
- Group elements into connected components, merge groups → union-find
- "Are a and b in the same group?" repeatedly → union-find
- Cycle detection in an undirected graph, Kruskal's MST → union-find

## Visual
```
Elements 0..4, parent[] array:
 parent: [0, 0, 1, 3, 3]

 forest:  0 ← 1 ← 2       3 ← 4
 root(2) = 0 (follow parent until parent[x] == x)

union(2, 4): root(2)=0, root(4)=3 → parent[3] = 0
 result:  0 ← 1 ← 2
          0 ← 3 ← 4
```

## Java template
```java
class DSU {
    int[] parent, rank;
    DSU(int n) {
        parent = new int[n]; rank = new int[n];
        for (int i = 0; i < n; i++) parent[i] = i;
    }
    int find(int x) {
        if (parent[x] != x) parent[x] = find(parent[x]);   // path compression
        return parent[x];
    }
    boolean union(int a, int b) {
        int ra = find(a), rb = find(b);
        if (ra == rb) return false;                        // already connected
        if (rank[ra] < rank[rb]) { int t = ra; ra = rb; rb = t; }
        parent[rb] = ra;
        if (rank[ra] == rank[rb]) rank[ra]++;              // union by rank
        return true;
    }
}
```

## Operations
| Operation | Time |
|---|---|
| find, union | O(α(n)) amortized, effectively constant |
| space | O(n) |

## Pitfalls
- Without path compression or union by rank, worst case is O(n) per op.
- `union` returns false when already connected: that's how cycle detection works.
- Recursive `find` can overflow for huge chains; iterative version is safer in deep cases.

## Recall
<details><summary>Answer</summary>

How do you detect a cycle in an undirected graph with DSU? For each edge (u, v), if `union(u, v)` returns false, the edge closes a cycle.
</details>
