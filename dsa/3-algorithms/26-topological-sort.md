# 26 Topological Sort
Status: `new`
Tags: graph, DAG, ordering
Group: Graphs > Traversal
Book ref: ch. 16.1, 16.2

## Objectives
- **Objective 1: produce a valid order** of tasks that respects every dependency.
- **Objective 2: detect a cycle** in a directed graph.
- **Objective 3: longest path in a DAG**: earliest finish time, or the longest chain of dependencies.

| # | Problem | Objective |
|---|---|---|
| 1 | Course Schedule II (210) | 1 |
| 2 | Course Schedule (207) | 2 |
| 3 | Parallel Courses (1136) | 3 |
| 4 | Longest Increasing Path in a Matrix (329) | 3 |

## Idea
A topological order lists every task after all of its prerequisites. Kahn's method repeatedly takes a task with no unfinished prerequisites (in-degree zero), outputs it, and removes its outgoing dependencies. If some tasks are never output, they wait on each other in a cycle.

## Real-life usage
- Build systems: compile a library before the programs that use it.
- Course planning: the order in which to take courses with prerequisites.
- Spreadsheet recalculation: compute a cell after the cells it depends on.
- Project scheduling: the earliest date each task can start, from its dependencies.

## Why it works
A node with in-degree zero has no unfinished prerequisites, so it is safe to output now. Removing it can only free other nodes. If the process stops early, every remaining node has an incoming edge from another remaining node, which forms a cycle, so no valid order exists.

## Limits
- Only directed acyclic graphs have a topological order. Undirected graphs do not.
- Orders are not unique. Any valid order is correct unless the problem demands a specific one.
- For the longest path, the DAG must be the structure of the problem, not just any graph.

## Complexity
| Item | Cost |
|---|---|
| Time | O(V + E) |
| Space | O(V + E) |

## Implementation
```java
// Kahn's algorithm: topological order, or null if there is a cycle
static int[] topoSort(int n, List<List<Integer>> adj) {
    int[] indeg = new int[n];
    for (int u = 0; u < n; u++) for (int v : adj.get(u)) indeg[v]++;
    Queue<Integer> q = new ArrayDeque<>();
    for (int i = 0; i < n; i++) if (indeg[i] == 0) q.offer(i);
    int[] order = new int[n];
    int k = 0;
    while (!q.isEmpty()) {
        int u = q.poll();
        order[k++] = u;
        for (int v : adj.get(u)) if (--indeg[v] == 0) q.offer(v);
    }
    return k == n ? order : null;        // fewer than n outputs means a cycle
}

// Longest path (in edges) from any node, processed in topological order
static int longestPath(int n, List<List<Integer>> adj, int[] order) {
    int[] dp = new int[n];
    int best = 0;
    for (int u : order) {
        for (int v : adj.get(u)) {
            dp[v] = Math.max(dp[v], dp[u] + 1);
            best = Math.max(best, dp[v]);
        }
    }
    return best;
}
```

## Variants
| Variant | Change | When to use |
|---|---|---|
| DFS topological sort | post-order reversed, with three colours | cycle detection with DFS (page 29) |
| Lexicographically smallest order | priority queue instead of queue | ties must be broken by label |
| Longest path | relax `dp[v] = max(dp[u] + 1)` in topological order | critical path, longest chain |
| Count orders | DP over subsets | small graphs only |

## Pitfalls
- Topological sort needs in-degrees of the directed graph. Undirected graphs have no order.
- The cycle check is `k < n`, not a visited flag.
- Parallel edges count twice in in-degree; that is consistent, so the algorithm still works.

## Recall
<details><summary>Answer</summary>

How does Kahn's algorithm detect a cycle? If fewer than n nodes are output, the remaining nodes each wait on another remaining node, which is a cycle.
</details>
