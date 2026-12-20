# 33 Floyd-Warshall
Status: `new`
Tags: graph, shortest path, DP
Group: Graphs > Shortest paths
Book ref: ch. 13.3
Java tool: [Graph](../2-data-structures/12-graph.md), [Dijkstra](31-dijkstra.md) for the single-source alternative

## Objectives
- **Objective 1: all-pairs shortest distances** in one run, with negative edges allowed (no negative cycles).
- **Objective 2: transitive closure**: which nodes can reach which, using the same loop with booleans.
- **Objective 3: detect negative cycles** from the diagonal of the distance matrix.

| # | Problem | Objective |
|---|---|---|
| 1 | Find the City With the Smallest Number of Neighbors (1334) | 1 |
| 2 | Network Delay Time, all pairs variant (interview drill) | 1 |
| 3 | Evaluate Division (399) | 1 |
| 4 | Find if Path Exists in Graph, many queries (reachability drill) | 2 |

## Idea
Let `d[i][j]` be the best distance from `i` to `j` using only intermediate nodes from `0..k-1`. Start with direct edges. Then add node `k` as an allowed intermediate: `d[i][j] = min(d[i][j], d[i][k] + d[k][j])`. After all `n` rounds, every intermediate is allowed and the matrix holds all shortest distances.

## Real-life usage
- Travel-time tables for a small set of cities or data centres, computed once and queried many times.
- Routing tables inside a small cluster, where every node needs the cost to every other node.
- Dependency closure: if module A needs B and B needs C, reachability tells you whether A transitively needs C.
- Access control: a permission graph where you ask "can user X reach resource Y through any chain of grants?"

## Why it works
Induction on `k`. Take a shortest path from `i` to `j` that uses intermediates from `0..k`. Either it avoids `k`, so its cost is already in `d[i][j]` from round `k-1`, or it passes through `k` once, splitting into a path `i→k` and a path `k→j`, both using only `0..k-1`. The update covers the second case. A shortest path never needs to visit the same node twice when there are no negative cycles, so the induction is complete.

## Limits
- **Time O(n³)** and **memory O(n²)**. Practical for n up to a few hundred. Not for road networks with millions of nodes.
- **Negative cycles** make distances meaningless. After the loops, `d[i][i] < 0` means node `i` lies on a negative cycle.
- **Overflow**: adding two large `INF` values overflows `int`. Guard with `d[i][k] < INF` or use `long` with a large `INF`.
- Single-source Dijkstra or Bellman-Ford is cheaper when you need one source only.

## Complexity
| Item | Cost |
|---|---|
| Time | O(n³) |
| Space | O(n²) |
| Initialisation | O(n² + m) |

## Implementation
```java
import java.util.Arrays;

final class FloydWarshall {
    static final long INF = Long.MAX_VALUE / 4;

    // edges: {u, v, w} directed. Returns the distance matrix.
    static long[][] shortestPaths(int n, int[][] edges) {
        long[][] d = new long[n][n];
        for (long[] row : d) Arrays.fill(row, INF);
        for (int i = 0; i < n; i++) d[i][i] = 0;
        for (int[] e : edges) {
            d[e[0]][e[1]] = Math.min(d[e[0]][e[1]], e[2]);
        }
        for (int k = 0; k < n; k++) {
            for (int i = 0; i < n; i++) {
                if (d[i][k] == INF) continue;
                for (int j = 0; j < n; j++) {
                    if (d[k][j] == INF) continue;
                    d[i][j] = Math.min(d[i][j], d[i][k] + d[k][j]);
                }
            }
        }
        return d;
    }

    // true if some node lies on a negative cycle
    static boolean hasNegativeCycle(long[][] d) {
        for (int i = 0; i < d.length; i++) {
            if (d[i][i] < 0) return true;
        }
        return false;
    }

    // transitive closure: reach[i][j] true if j is reachable from i
    static boolean[][] closure(int n, int[][] edges) {
        boolean[][] r = new boolean[n][n];
        for (int i = 0; i < n; i++) r[i][i] = true;
        for (int[] e : edges) r[e[0]][e[1]] = true;
        for (int k = 0; k < n; k++)
            for (int i = 0; i < n; i++)
                if (r[i][k])
                    for (int j = 0; j < n; j++)
                        r[i][j] = r[i][j] || r[k][j];
        return r;
    }
}
```

## Variants
| Variant | Change | When to use |
|---|---|---|
| Path reconstruction | keep `next[i][j]`; on update set `next[i][j] = next[i][k]` | need the actual route, not just the cost |
| Transitive closure | booleans with `||` and `&&` | reachability only |
| Negative cycle check | test `d[i][i] < 0` after the loops | graphs with negative weights |
| Bottleneck paths | replace `+` with `max` and `min` with `min`, weight = capacity | widest path between all pairs |
| Many queries, few updates | run once, answer each query in O(1) | repeated distance lookups |

## Pitfalls
- Forgetting `d[i][i] = 0`. Then self-distances look infinite.
- Putting `k` in the inner loop. The order of the three loops is fixed: `k` outermost.
- Trusting results when a negative cycle exists.

## Recall
<details><summary>Answer</summary>

Why must `k` be the outermost loop? Each round only lets node `k` act as a new intermediate. If `k` were inner, some `d[i][k]` values would be read before round `k` had finished, so the induction over intermediates would break.
</details>
