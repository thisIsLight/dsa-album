# 28 Cycle detection
Status: `new`
Tags: graph, DAG
Group: Graphs > Traversal
Book ref: ch. 12.3, 16.1
Java tool: [Graph](../2-data-structures/12-graph.md), [DFS and BFS](25-dfs-bfs.md)

## Objectives
- **Objective 1: detect a cycle in an undirected graph** with DFS and a parent check.
- **Objective 2: detect a cycle in a directed graph** with three colours (white, grey, black).
- **Objective 3: count edges per component** as a quick test for "is this component a tree".

| # | Problem | Objective |
|---|---|---|
| 1 | Graph Valid Tree (261) | 1 |
| 2 | Course Schedule (207) | 2 |
| 3 | Course Schedule II (210) | 2 (also returns an order) |
| 4 | Redundant Connection (684) | 1 |

## Idea
A DFS walks down one path at a time. If it reaches a node that is still on the current path, the walk has closed a loop. Undirected graphs need one extra rule: the edge you just came along does not count. Directed graphs need a third state, "on the current path", so that a cross edge to a finished node is not mistaken for a loop.

## Real-life usage
- Build systems and package managers: a dependency cycle means the build can never finish.
- Course prerequisites: a cycle means no valid order to take the courses.
- Spreadsheet and formula engines: a cell that refers back to itself through other cells.
- Network checks: a loop in a topology that should be a tree, which causes broadcast storms.

## Why it works
In an undirected DFS, every non-tree edge goes from a node to one of its ancestors, so reaching a visited node that is not the parent means an ancestor was reached again, which closes a cycle. In a directed DFS, a back edge is an edge to a node that is still open (grey). Only back edges prove a cycle. Cross and forward edges go to finished nodes and do not.

## Limits
- Recursion depth equals the longest path. Very deep graphs (a chain of 10⁵ nodes) can overflow the default Java stack. Use an explicit stack or run in a thread with a larger stack.
- The undirected test needs simple graphs. A repeated edge between the same two nodes looks like a cycle of length 2 unless you track edge ids.
- Counting `edges == nodes - 1` per component only works for undirected graphs, and only as a tree test.

## Complexity
| Item | Cost |
|---|---|
| Time | O(n + m) |
| Space | O(n) for colours and recursion |

## Implementation
```java
import java.util.*;

final class CycleDetection {
    // Undirected: true if the graph has a cycle. adj is a symmetric adjacency list.
    static boolean hasCycleUndirected(int n, List<List<Integer>> adj) {
        boolean[] seen = new boolean[n];
        for (int s = 0; s < n; s++) {
            if (!seen[s] && dfsUndirected(s, -1, adj, seen)) return true;
        }
        return false;
    }

    private static boolean dfsUndirected(int u, int parent, List<List<Integer>> adj, boolean[] seen) {
        seen[u] = true;
        for (int v : adj.get(u)) {
            if (v == parent) continue;          // the edge we came from
            if (seen[v]) return true;           // reached an ancestor again
            if (dfsUndirected(v, u, adj, seen)) return true;
        }
        return false;
    }

    // Directed: colour 0 = white, 1 = grey (on the path), 2 = black (finished).
    // Returns a topological order, or null if there is a cycle.
    static int[] topoOrOnCycle(int n, List<List<Integer>> adj) {
        int[] colour = new int[n];
        int[] order = new int[n];
        int[] pos = {n};                        // fill order from the back
        for (int s = 0; s < n; s++) {
            if (colour[s] == 0 && !dfsDirected(s, adj, colour, order, pos)) return null;
        }
        return order;
    }

    private static boolean dfsDirected(int u, List<List<Integer>> adj, int[] colour, int[] order, int[] pos) {
        colour[u] = 1;
        for (int v : adj.get(u)) {
            if (colour[v] == 1) return false;   // back edge: cycle
            if (colour[v] == 0 && !dfsDirected(v, adj, colour, order, pos)) return false;
        }
        colour[u] = 2;
        order[--pos[0]] = u;                    // finished: place at the back
        return true;
    }
}
```

## Variants
| Variant | Change | When to use |
|---|---|---|
| Find the cycle | keep a parent array; on a back edge walk parents from `u` to `v` | need the actual loop |
| Kahn's algorithm | remove in-degree-0 nodes with a queue; cycle if nodes remain | iterative, no recursion |
| Tree check | connected and `edges == nodes - 1` | undirected, "is this a tree" |
| Edge-id tracking | pass the edge id, not the parent node | multigraphs |

## Pitfalls
- Using only "visited" for directed graphs. Cross edges to finished nodes are not cycles.
- Forgetting the parent check for undirected graphs. Every edge looks like a cycle.
- Checking `colour` after recursion instead of during it.

## Recall
<details><summary>Answer</summary>

In a directed graph, why is "visited" not enough? A visited node may be finished, so an edge to it is a cross or forward edge, which is not a loop. Only a node still on the current path (grey) proves a cycle.
</details>
