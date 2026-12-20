# 30 DAG path counting
Status: `new`
Tags: graph, DAG, DP
Group: Graphs > Traversal
Book ref: ch. 16.2
Java tool: [Topological sort](26-topological-sort.md), [Graph](../2-data-structures/12-graph.md)

## Objectives
- **Objective 1: count paths** from a source to every node in a DAG.
- **Objective 2: find the longest or shortest path** in a DAG, in topological order.
- **Objective 3: find nodes that every path must use** (for example, mandatory stops).

| # | Problem | Objective |
|---|---|---|
| 1 | Unique Paths (62) | 1 (grid is a DAG) |
| 2 | Longest Increasing Path in a Matrix (329) | 2 |
| 3 | Number of Ways to Arrive at Destination (1976) | 1 with weights (shortest paths counted) |
| 4 | Parallel Courses (1136) | 2 (longest chain) |

## Idea
Process nodes in topological order. The number of paths to a node is the sum of the path counts of its predecessors. Longest or shortest path works the same way, with `max` or `min` in place of sum. Every predecessor is finished before its successor is reached, so each value is final when used.

## Real-life usage
- Counting possible build or deployment orders that reach a given step.
- Project scheduling (critical path): the longest chain of dependent tasks decides the finish date.
- Ways to earn a score in a game with forced move order.
- Counting paths in a compiled expression graph, for example when estimating how many execution routes exist.

## Why it works
In a DAG, a path to `v` ends with an edge from some predecessor `u`. Each such path is a path to `u` followed by the edge. So `ways[v]` equals the sum of `ways[u]` over predecessors. Topological order guarantees every `ways[u]` is complete before it is read. Without a cycle, no value depends on itself, so the recurrence is well-founded.

## Limits
- Only DAGs. If there is a cycle, the number of paths can be infinite, and the recurrence has no base order.
- Counts can grow exponentially. Use modular arithmetic (for example mod 10⁹+7) when the problem asks for that.
- Longest path in a general graph is NP-hard. The DAG structure is what makes it easy.

## Complexity
| Item | Cost |
|---|---|
| Time | O(n + m) after the topological order |
| Space | O(n) |

## Implementation
```java
import java.util.*;

final class DagPaths {
    static final long MOD = 1_000_000_007L;

    // Number of paths from src to every node. order = topological order.
    static long[] countPaths(int n, List<List<Integer>> adj, int[] order, int src) {
        long[] ways = new long[n];
        ways[src] = 1;
        for (int u : order) {
            if (ways[u] == 0) continue;
            for (int v : adj.get(u)) {
                ways[v] = (ways[v] + ways[u]) % MOD;
            }
        }
        return ways;
    }

    // Longest path length (edges) from src to every node; -1 if unreachable.
    static int[] longestFrom(int n, List<List<Integer>> adj, int[] order, int src) {
        int[] best = new int[n];
        Arrays.fill(best, -1);
        best[src] = 0;
        for (int u : order) {
            if (best[u] < 0) continue;
            for (int v : adj.get(u)) {
                best[v] = Math.max(best[v], best[u] + 1);
            }
        }
        return best;
    }
}
```

The `order` array comes from [Topological sort](26-topological-sort.md).

## Variants
| Variant | Change | When to use |
|---|---|---|
| Shortest path count | keep min distance and count only ties | number of shortest routes |
| Mandatory nodes | count from source to `v` times count from `v` to sink, equal to total | nodes on every path |
| Reverse counting | process in reverse order from the sink | counts to a target |
| Weighted longest path | `best[u] + w` instead of `+ 1` | critical path in a schedule |

## Pitfalls
- Processing nodes before all predecessors are done. Always use the topological order.
- Forgetting the modulus, which overflows `long` on large inputs.
- Confusing "ways" with "distinct nodes visited".

## Recall
<details><summary>Answer</summary>

Why does the recurrence need topological order and not just any order? Each value must be complete before it is pushed forward. A topological order guarantees all predecessors of a node are processed first, so its count is final.
</details>
