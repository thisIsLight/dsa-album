# 32 Bellman-Ford and 0-1 BFS
Status: `new`
Tags: graph, shortest path
Group: Graphs > Shortest paths
Book ref: ch. 13.1, 13.2 (negative edges)

## Objectives
- **Objective 1: shortest paths with negative edges**, when no negative cycle is reachable.
- **Objective 2: detect a negative cycle** with one extra relaxation pass.
- **Objective 3: shortest path using at most K edges**, one round per allowed edge.
- **Objective 4: shortest path when weights are 0 or 1**, with a deque (0-1 BFS).

| # | Problem | Objective |
|---|---|---|
| 1 | Cheapest Flights Within K Stops (787) | 3 |
| 2 | Minimum Cost to Make at Least One Valid Path in a Grid (1368) | 4 |
| 3 | Network Delay Time (743), Bellman-Ford version | 1 |

## Idea
Relax every edge repeatedly. A shortest path has at most V−1 edges, so after V−1 full rounds every shortest path has been found. If another round still improves some distance, a negative cycle is reachable from the source, and distances there are undefined.

0-1 BFS applies the same relaxation with a deque: a 0-weight edge is pushed to the front, a 1-weight edge to the back, so the deque stays sorted by distance.

## Real-life usage
- Currency arbitrage: a negative cycle in log-exchange-rates means free money (detected by Bellman-Ford).
- Flight search with a limit on connections: the cheapest route with at most K stops.
- Grid routing where some moves are free and others cost one unit (0-1 BFS).
- Cost graphs with rebates: some edges give back money.

## Why it works
Each round fixes at least one more edge on every shortest path, so V−1 rounds suffice when no negative cycle exists. For the K-stop variant, round `i` gives the best distance using at most `i` edges, so reading from the previous round avoids counting a path twice. For 0-1 BFS, the deque keeps nodes ordered by distance, so the first time a node is popped its distance is final.

## Limits
- Bellman-Ford is O(V·E), too slow for very large graphs.
- Negative cycles make shortest paths undefined. The extra round detects them, but cannot give a path.
- 0-1 BFS only works for weights 0 and 1. For larger weights, use Dijkstra.

## Complexity
| Algorithm | Time | Space |
|---|---|---|
| Bellman-Ford | O(V · E) | O(V) |
| 0-1 BFS | O(V + E) | O(V) |

## Implementation
```java
// Bellman-Ford over an edge list {u, v, w}. Returns null if a negative cycle is reachable.
static long[] bellmanFord(int n, int[][] edges, int src) {
    long INF = Long.MAX_VALUE / 4;
    long[] dist = new long[n];
    Arrays.fill(dist, INF);
    dist[src] = 0;
    for (int round = 0; round < n - 1; round++) {
        boolean changed = false;
        for (int[] e : edges) {
            if (dist[e[0]] != INF && dist[e[0]] + e[2] < dist[e[1]]) {
                dist[e[1]] = dist[e[0]] + e[2];
                changed = true;
            }
        }
        if (!changed) break;                 // early exit when nothing improves
    }
    for (int[] e : edges) {                  // extra round: any improvement means a negative cycle
        if (dist[e[0]] != INF && dist[e[0]] + e[2] < dist[e[1]]) return null;
    }
    return dist;
}

// 0-1 BFS: weights are 0 or 1. g.get(u) lists {v, w}.
static int[] zeroOneBfs(int n, List<List<int[]>> g, int src) {
    int[] dist = new int[n];
    Arrays.fill(dist, Integer.MAX_VALUE);
    dist[src] = 0;
    Deque<Integer> dq = new ArrayDeque<>();
    dq.offerFirst(src);
    while (!dq.isEmpty()) {
        int u = dq.pollFirst();
        for (int[] e : g.get(u)) {
            if (dist[u] + e[1] < dist[e[0]]) {
                dist[e[0]] = dist[u] + e[1];
                if (e[1] == 0) dq.offerFirst(e[0]); else dq.offerLast(e[0]);
            }
        }
    }
    return dist;
}
```

## Variants
| Variant | Change | When to use |
|---|---|---|
| At most K edges | run K+1 rounds, read distances from the previous round | Cheapest Flights Within K Stops |
| Negative cycle check | the extra round, without a path | arbitrage detection |
| SPFA | queue of nodes whose distance changed | average-case speed-up, same worst case |
| Grid with free moves | 0-1 BFS on cells | minimum effort or cost grids |

## Pitfalls
- Overflow: `Long.MAX_VALUE` plus a negative weight is fine, but adding to `MAX_VALUE` overflows. Use a large finite `INF` and check before adding.
- A negative cycle makes distances meaningless, even for nodes that are not on the cycle.
- In 0-1 BFS, a node may be pushed more than once. The relaxation check keeps the result correct.

## Recall
<details><summary>Answer</summary>

Why does Bellman-Ford use V−1 rounds? A shortest path has at most V−1 edges, and each round fixes at least one more edge on it.
</details>
