# 17 Minimum Spanning Tree: Kruskal and Prim
Status: `new`
Java tool: [Union-Find](../2-data-structures/15-union-find.md), [PriorityQueue](../1-java-toolkit/11-priorityqueue.md)

## Objectives
- **Objective 1: minimum total cost to connect all nodes** (MST weight).
- **Objective 2: check connectivity or count components** as edges are added (DSU).
- **Objective 3: pick the minimum-cost set of edges** that keeps the graph connected, given a dense graph (Prim).

```
Minimum spanning tree
├── Obj 1: MST weight        → Kruskal (sort edges, DSU) or Prim (heap)
├── Obj 2: connectivity      → DSU unions, count = components
└── Obj 3: dense graph       → Prim, O(V²) or heap version
```

| # | Problem | Objective |
|---|---|---|
| 1 | Min Cost to Connect All Points (1584) | 1 |
| 2 | Number of Connected Components in an Undirected Graph (323) | 2 |
| 3 | Redundant Connection (684) | 2 |

## Triggers
- Connect all nodes with minimum total edge weight → MST
- Kruskal: edges list, sort by weight, use DSU to skip cycles
- Prim: grow from a node, pick cheapest edge to outside (heap)

## Visual
```
Kruskal: sort edges by weight, add if it joins two components

edges: A-B 1, B-C 2, A-C 3, C-D 4
take A-B (1) ✓   take B-C (2) ✓   skip A-C (3): cycle   take C-D (4) ✓
MST weight = 7
```

## Java template
```java
// Kruskal
Arrays.sort(edges, Comparator.comparingInt(e -> e[2]));  // e = {u, v, w}
DSU d = new DSU(n);
long total = 0;
int used = 0;
for (int[] e : edges) {
    if (d.union(e[0], e[1])) { total += e[2]; used++; }
}
boolean connected = used == n - 1;
```

## Complexity
Kruskal: O(E log E) for sort, plus near-constant DSU ops. Prim with a binary heap: O(E log V).

## Pitfalls
- Kruskal: use `long` for total weight.
- Kruskal works on disconnected graphs but gives a forest; check `used == n - 1`.
- Prim is better for dense graphs; Kruskal is simpler when edges are already a list.

## Recall
<details><summary>Answer</summary>

In Kruskal, what does `union` returning false mean? The edge joins two nodes already connected, so adding it would form a cycle; skip it.
</details>
