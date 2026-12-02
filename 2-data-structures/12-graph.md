# 12 Graph
Status: `new`

## Objectives
- **Objective 1: model relations** between entities as nodes and edges.
- **Objective 2: choose a representation** for the graph's density.
- **Objective 3: copy a structure** that may contain cycles.

```
Graph
├── Obj 1: model        → nodes, directed or undirected, weighted or not
├── Obj 2: represent    → adjacency list (sparse), matrix (dense, O(1) edge check)
└── Obj 3: copy         → map original → copy, reuse existing copies
```

| # | Canonical use | Objective |
|---|---|---|
| 1 | Clone Graph (133) | 3 |
| 2 | Course Schedule (207) | 1 |
| 3 | Network Delay Time (743) | 2 |

## Triggers
- Entities with relations, networks, routes, dependencies → graph
- "Connected?", "shortest path?", "order of tasks?" → graph

## Visual
```
Undirected, unweighted          Directed, weighted
  1 ─── 2                         1 ─5→ 2
  │     │                         │      │
  4 ─── 3                         ↓2     ↓1
                                  4 ←── 3

Adjacency matrix (n=4)          Adjacency list
   1 2 3 4                       1: [2, 4]
1 [0 1 0 1]                      2: [1, 3]
2 [1 0 1 0]                      3: [2, 4]
3 [0 1 0 1]                      4: [1, 3]
4 [1 0 1 0]
```

## Representation
- **Adjacency list:** `List<List<int[]>>`; space O(V + E). Default choice for sparse graphs.
- **Adjacency matrix:** `int[V][V]`; space O(V²). Good for dense graphs or O(1) edge check.
- Directed vs undirected; weighted vs unweighted; cycles allowed or not.

## Java template
```java
int n = 4;
List<List<Integer>> adj = new ArrayList<>();
for (int i = 0; i < n; i++) adj.add(new ArrayList<>());
adj.get(u).add(v);
adj.get(v).add(u);            // undirected only

// Weighted: {neighbour, weight}
List<List<int[]>> g = new ArrayList<>();
g.get(u).add(new int[]{v, w});
```

## Operations
| Operation | Adjacency list | Adjacency matrix |
|---|---|---|
| check edge (u, v) | O(deg u) | O(1) |
| iterate neighbours of u | O(deg u) | O(V) |
| space | O(V + E) | O(V²) |

## Pitfalls
- Forgetting to add both directions for undirected graphs.
- Graph may be disconnected: run traversal from every node.
- Self-loops and multi-edges change degree counts.

## Recall
<details><summary>Answer</summary>

For a sparse graph with 10⁵ nodes and 10⁵ edges, which representation and why? Adjacency list: O(V + E) space; a matrix would need 10¹⁰ cells.
</details>
