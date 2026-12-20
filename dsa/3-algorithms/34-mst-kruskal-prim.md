# 34 Minimum Spanning Tree: Kruskal and Prim
Status: `new`
Tags: graph, MST, greedy
Group: Graphs > Connectivity and flow
Book ref: ch. 15.1–15.3
Java tool: [Union-Find](../2-data-structures/15-union-find.md), [PriorityQueue](../1-java-toolkit/11-priorityqueue.md)

## Objectives
- **Objective 1: minimum total cost to connect all nodes** (the MST weight).
- **Objective 2: connectivity and components** as edges are added, with union-find.
- **Objective 3: minimum-cost connection for dense graphs**, growing one tree from a start node (Prim).

| # | Problem | Objective |
|---|---|---|
| 1 | Min Cost to Connect All Points (1584) | 1 |
| 2 | Number of Connected Components in an Undirected Graph (323) | 2 |
| 3 | Redundant Connection (684) | 2 |

## Idea
A spanning tree connects every node with exactly V−1 edges and no cycles. The minimum spanning tree (MST) is the cheapest such tree. Kruskal adds edges from cheapest to most expensive, skipping any edge that would close a cycle. Prim grows one tree from a start node, always adding the cheapest edge that reaches a new node.

## Real-life usage
- Laying the least expensive cable or pipe network that connects every town.
- Clustering: remove the most expensive edges of an MST to split data into groups.
- Approximate travelling-salesman tours: an MST is a building block for many heuristics.
- Connecting points with minimal total wiring, such as sensors in a field.

## Why it works
Cut property: for any cut that splits the nodes into two sides, the cheapest edge crossing it belongs to some MST. Kruskal's choice always takes the cheapest edge that does not close a cycle, so it is safe by this rule. Prim's choice is the cheapest edge leaving the growing tree, which is a cut too. Both produce a tree of minimum total weight.

## Limits
- Requires a connected graph for a spanning tree. For disconnected graphs, you get a minimum spanning forest.
- Kruskal sorts all edges, so it is best for sparse graphs. Prim with an array is best for dense graphs.
- Ties do not change the total weight, but they can change which tree you get.

## Complexity
| Algorithm | Time | Space |
|---|---|---|
| Kruskal | O(E log E) for the sort, plus near-constant union-find | O(V + E) |
| Prim (binary heap) | O(E log V) | O(V + E) |

## Implementation
```java
// Kruskal: edges {u, v, w}. Returns MST weight, or -1 if the graph is disconnected.
static long kruskal(int n, int[][] edges) {
    Arrays.sort(edges, Comparator.comparingInt(e -> e[2]));
    int[] parent = new int[n];
    for (int i = 0; i < n; i++) parent[i] = i;
    long total = 0;
    int used = 0;
    for (int[] e : edges) {
        int a = find(parent, e[0]), b = find(parent, e[1]);
        if (a != b) {
            parent[a] = b;
            total += e[2];
            used++;
        }
    }
    return used == n - 1 ? total : -1;
}

static int find(int[] p, int x) {
    while (p[x] != x) { p[x] = p[p[x]]; x = p[x]; }   // path halving
    return x;
}

// Prim with a heap: g.get(u) lists {v, w}. Returns MST weight, or -1 if disconnected.
static long prim(int n, List<List<int[]>> g) {
    boolean[] inTree = new boolean[n];
    PriorityQueue<int[]> pq = new PriorityQueue<>(Comparator.comparingInt(a -> a[1]));
    pq.offer(new int[]{0, 0});
    long total = 0;
    int taken = 0;
    while (!pq.isEmpty()) {
        int[] cur = pq.poll();
        int u = cur[0];
        if (inTree[u]) continue;
        inTree[u] = true;
        total += cur[1];
        taken++;
        for (int[] e : g.get(u)) if (!inTree[e[0]]) pq.offer(new int[]{e[0], e[1]});
    }
    return taken == n ? total : -1;
}
```

## Variants
| Variant | Change | When to use |
|---|---|---|
| Maximum spanning tree | sort edges descending | most valuable connections |
| Cycle detection | an edge whose ends are already joined closes a cycle | Redundant Connection |
| Dense Prim | O(V²) array version, no heap | complete or nearly complete graphs |
| Clustering | run Kruskal, stop when k components remain | k clusters from distances |

## Pitfalls
- Use `long` for total weight.
- Check `used == n - 1` to detect a disconnected graph.
- Prim's `inTree` check on pop is essential, or the same node is counted twice.

## Recall
<details><summary>Answer</summary>

In Kruskal, what does a `find` returning the same root for both ends mean? The edge would join two nodes already connected, so adding it would close a cycle. Skip it.
</details>
