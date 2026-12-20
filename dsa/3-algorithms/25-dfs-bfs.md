# 25 DFS and BFS (graph traversal)
Status: `new`
Tags: graph, search, traversal
Group: Graphs > Traversal
Book ref: ch. 12.1–12.3
Java tool: [Queue](../1-java-toolkit/09-queue.md), [Stack](../1-java-toolkit/12-stack.md), [Graph](../2-data-structures/12-graph.md)

## Objectives
- **Objective 1: reachability and connectivity**: can u reach v, and how many components exist.
- **Objective 2: shortest distance in an unweighted graph**: BFS by level.
- **Objective 3: detect a cycle in an undirected graph**: DFS with a parent check, or union-find (page 15 of the data-structure section).
- **Objective 4: copy a graph**: clone nodes with a map from original to copy.
- **Objective 5: spread from many sources**: BFS seeded with every source at distance 0.

| # | Problem | Objective |
|---|---|---|
| 1 | Number of Connected Components in an Undirected Graph (323) | 1 |
| 2 | Word Ladder (127) | 2 |
| 3 | Shortest Path in Binary Matrix (1091) | 2 |
| 4 | Clone Graph (133) | 4 |
| 5 | Rotting Oranges (994) | 5 |
| 6 | Number of Islands (200) | 1 |

## Idea
Both searches visit every node reachable from a start. DFS goes as deep as possible before backtracking, using a stack or recursion. BFS visits nodes in rings by distance, using a queue. For unweighted shortest paths, BFS is the right tool, because the first time it reaches a node is along a shortest path.

## Real-life usage
- Social networks: friends-of-friends, or how many separate groups of users exist.
- Web crawlers: visiting every link reachable from a seed page.
- Routing in a network with equal-cost links: the fewest hops between two machines (BFS).
- Flood fill in image editors: recolouring a connected region.

## Why it works
BFS adds nodes to the queue in non-decreasing distance order. So when a node is first reached, that distance is minimal. DFS marks every node it reaches, so each node is processed once, and a component is fully explored before the search returns.

## Limits
- BFS on a weighted graph gives the wrong answer; use Dijkstra (page 15).
- Recursive DFS overflows on long paths. Use an explicit stack for large graphs.
- Both need a visited set. Without it, cycles loop forever.

## Complexity
| Item | Cost |
|---|---|
| Time | O(V + E) |
| Space | O(V) for visited and the queue or stack |

## Implementation
```java
// BFS: unweighted shortest distances from src
static int[] bfsDistances(int n, List<List<Integer>> adj, int src) {
    int[] dist = new int[n];
    Arrays.fill(dist, -1);
    Queue<Integer> q = new ArrayDeque<>();
    dist[src] = 0;
    q.offer(src);
    while (!q.isEmpty()) {
        int u = q.poll();
        for (int v : adj.get(u)) {
            if (dist[v] == -1) {            // mark when enqueued
                dist[v] = dist[u] + 1;
                q.offer(v);
            }
        }
    }
    return dist;
}

// Count connected components with an iterative DFS
static int components(int n, List<List<Integer>> adj) {
    boolean[] seen = new boolean[n];
    int count = 0;
    for (int s = 0; s < n; s++) {
        if (seen[s]) continue;
        count++;
        Deque<Integer> stack = new ArrayDeque<>();
        stack.push(s);
        seen[s] = true;
        while (!stack.isEmpty()) {
            int u = stack.pop();
            for (int v : adj.get(u)) {
                if (!seen[v]) { seen[v] = true; stack.push(v); }
            }
        }
    }
    return count;
}
```

## Variants
| Variant | Change | When to use |
|---|---|---|
| Multi-source BFS | enqueue all sources at distance 0 | spread from many starts (rotting oranges) |
| Grid BFS | neighbours are four cells | mazes, shortest path in a matrix |
| Word ladder | neighbours are words one letter apart | transformations with a dictionary |
| Clone graph | map original node to its copy | deep copy with cycles |

## Pitfalls
- Mark visited when enqueuing (BFS), not when dequeuing, or nodes are queued many times.
- Disconnected graphs: loop over all nodes and start a new search from each unseen one.
- Using DFS for shortest paths in unweighted graphs gives longer paths than necessary.

## Recall
<details><summary>Answer</summary>

Why is BFS correct for shortest distance in an unweighted graph? It reaches nodes in non-decreasing distance order, so the first arrival at a node is along a shortest path.
</details>
