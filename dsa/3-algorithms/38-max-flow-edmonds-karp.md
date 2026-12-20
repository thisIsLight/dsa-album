# 38 Max flow (Edmonds-Karp)
Status: `new`
Tags: graph, flow
Group: Graphs > Connectivity and flow
Book ref: ch. 20.1, 20.2
Java tool: [Graph](../2-data-structures/12-graph.md), [Queue](../2-data-structures/04-queue.md)

## Objectives
- **Objective 1: find the maximum amount of flow** from a source to a sink under edge capacities.
- **Objective 2: find a minimum cut** that separates source from sink, from the final residual graph.
- **Objective 3: reduce a problem to max flow**, such as disjoint paths and matching.

| # | Problem | Objective |
|---|---|---|
| 1 | Maximum Flow (classic drill) | 1 |
| 2 | Minimum Cut in a Network (drill) | 2 |
| 3 | Edge-Disjoint Paths (drill) | 3 |
| 4 | Project Selection (drill) | 2 |

## Idea
Keep a residual graph: each edge has remaining capacity, and each reverse edge lets you cancel flow later. Repeatedly find a path from source to sink with spare capacity, push as much as the smallest capacity on it, and update the residual edges. Stop when no such path exists. Edmonds-Karp uses BFS, so each path is the shortest in edges, which guarantees a bound on the number of rounds.

## Real-life usage
- Network capacity planning: the most data that can move from a data centre to a customer.
- Transport and logistics: the maximum number of trucks, under road limits, between two cities.
- Bipartite matching and assignment: the maximum number of workers matched to jobs.
- Image segmentation: separating foreground from background is a min cut on a pixel graph.

## Why it works
Max flow equals min cut. The residual graph after the algorithm stops has no path from source to sink, so the nodes reachable from the source form one side of a cut. Every edge leaving that side is saturated, so the cut's capacity equals the flow. No flow can exceed any cut, so both are optimal. Reverse edges let the algorithm undo earlier choices, which is what makes greedy path pushing correct.

## Limits
- Capacities must be non-negative integers for the simple version to terminate with clean values.
- Edmonds-Karp costs O(V E²) in the worst case. Dinic's algorithm is faster for large graphs.
- Dense graphs with huge capacities can make the basic version slow, which is why scaling exists.
- Requires a single source and sink. Multiple sources need a super-source with infinite capacity edges.

## Complexity
| Item | Cost |
|---|---|
| Time | O(V · E²) worst case |
| Space | O(V + E) |

## Implementation
```java
import java.util.*;

final class EdmondsKarp {
    private final int n;
    private final int[][] cap;             // residual capacity matrix (n <= a few hundred)

    EdmondsKarp(int n) {
        this.n = n;
        this.cap = new int[n][n];
    }

    // directed edge u -> v with capacity c
    void addEdge(int u, int v, int c) {
        cap[u][v] += c;
    }

    // maximum flow from s to t
    int maxFlow(int s, int t) {
        int flow = 0;
        int[] parent = new int[n];
        while (true) {
            Arrays.fill(parent, -1);
            parent[s] = s;
            ArrayDeque<Integer> queue = new ArrayDeque<>();
            queue.add(s);
            while (!queue.isEmpty() && parent[t] == -1) {
                int u = queue.poll();
                for (int v = 0; v < n; v++) {
                    if (parent[v] == -1 && cap[u][v] > 0) {
                        parent[v] = u;
                        queue.add(v);
                    }
                }
            }
            if (parent[t] == -1) break;      // no augmenting path: done
            int push = Integer.MAX_VALUE;
            for (int v = t; v != s; v = parent[v]) {
                push = Math.min(push, cap[parent[v]][v]);
            }
            for (int v = t; v != s; v = parent[v]) {
                cap[parent[v]][v] -= push;   // use up capacity
                cap[v][parent[v]] += push;   // reverse edge gains it back
            }
            flow += push;
        }
        return flow;
    }

    // after maxFlow: nodes reachable from s in the residual graph (one side of a min cut)
    boolean[] minCutSide(int s) {
        boolean[] seen = new boolean[n];
        ArrayDeque<Integer> queue = new ArrayDeque<>();
        seen[s] = true;
        queue.add(s);
        while (!queue.isEmpty()) {
            int u = queue.poll();
            for (int v = 0; v < n; v++) {
                if (!seen[v] && cap[u][v] > 0) {
                    seen[v] = true;
                    queue.add(v);
                }
            }
        }
        return seen;
    }
}
```

The matrix form keeps the code short. For sparse graphs with many nodes, store edges in lists with paired reverse edges instead.

## Variants
| Variant | Change | When to use |
|---|---|---|
| Node capacities | split each node into in and out with a capacity edge | node-disjoint paths |
| Min cut edges | edges from the reachable side to the other side that are saturated | the cut itself |
| Dinic's algorithm | BFS levels and blocking flow | larger graphs |
| Super source and sink | add a source with infinite edges to each real source | several sources or sinks |

## Pitfalls
- Adding the reverse edge's capacity as zero but not updating it on push. Both directions must change.
- Forgetting that `cap[u][v] += c` merges parallel edges, which is correct here but must be understood.
- Reading the flow from the matrix instead of summing pushes.

## Recall
<details><summary>Answer</summary>

Why does pushing flow along a reverse edge make the algorithm correct? A reverse edge means "undo some earlier flow". Allowing that lets the algorithm move flow onto a different route when the first choice blocks a better total.
</details>
