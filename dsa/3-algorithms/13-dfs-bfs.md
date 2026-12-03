# 13 DFS and BFS (graph traversal)
Status: `new`
Java tool: [Queue](../1-java-toolkit/09-queue.md), [Stack](../1-java-toolkit/12-stack.md), [Graph](../2-data-structures/12-graph.md)

## Objectives
- **Objective 1: reachability and connectivity**: can u reach v, and how many components exist.
- **Objective 2: shortest distance in an unweighted graph**: BFS by level.
- **Objective 3: detect a cycle in an undirected graph**: DFS with a parent check, or DSU (page 15).
- **Objective 4: copy or traverse a graph structure**: clone nodes with a map from original to copy.
- **Objective 5: spread from many sources**: BFS seeded with every source at distance 0.

```
DFS / BFS
├── Obj 1: reachability / components → DFS or BFS from every unvisited node
├── Obj 2: shortest unweighted path  → BFS, mark on enqueue
├── Obj 3: undirected cycle          → DFS, cycle if a visited neighbour is not the parent
├── Obj 4: clone / copy              → map<original, copy>, DFS or BFS
└── Obj 5: multi-source spread       → enqueue all sources first
```

| # | Problem | Objective |
|---|---|---|
| 1 | Number of Connected Components in an Undirected Graph (323) | 1 |
| 2 | Word Ladder (127) | 2 |
| 3 | Shortest Path in Binary Matrix (1091) | 2 |
| 4 | Clone Graph (133) | 4 |
| 5 | Rotting Oranges (994) | 5 |
| 6 | Number of Islands (200) | 1 |

## Triggers
- Shortest path in an unweighted graph, level by level → BFS
- Connectivity, components, cycle detection, path existence → DFS
- Islands, flood fill, reachability → DFS or BFS

## Visual
```
graph: 1-2, 1-3, 2-4, 3-4

BFS from 1 (queue):   1 | 2 3 | 4       distance(4) = 2
DFS from 1 (stack):   1 → 2 → 4 → 3     goes deep first
```

## Java template
```java
// BFS: shortest distances, unweighted
int[] dist = new int[n];
Arrays.fill(dist, -1);
Queue<Integer> q = new ArrayDeque<>();
dist[src] = 0; q.offer(src);
while (!q.isEmpty()) {
    int u = q.poll();
    for (int v : adj.get(u)) {
        if (dist[v] == -1) { dist[v] = dist[u] + 1; q.offer(v); }
    }
}

// DFS: recursive, marks visited
void dfs(int u, List<List<Integer>> adj, boolean[] seen) {
    seen[u] = true;
    for (int v : adj.get(u)) if (!seen[v]) dfs(v, adj, seen);
}
```

## Complexity
Time O(V + E). Space O(V) for visited and queue/stack.

## Pitfalls
- Mark visited when enqueuing (BFS), not when dequeuing, or nodes get added multiple times.
- Recursive DFS on a path graph can overflow the stack; iterate with an explicit stack.
- Disconnected graphs: loop over all nodes starting a new traversal.

## Recall
<details><summary>Answer</summary>

Why is BFS correct for shortest distance in an unweighted graph? It visits nodes in non-decreasing distance order, so the first time a node is reached is its shortest distance.
</details>
