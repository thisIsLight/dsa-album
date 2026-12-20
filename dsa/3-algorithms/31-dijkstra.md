# 31 Dijkstra
Status: `new`
Tags: graph, shortest path, heap
Group: Graphs > Shortest paths
Book ref: ch. 13.2
Java tool: [PriorityQueue](../1-java-toolkit/11-priorityqueue.md), [Graph](../2-data-structures/12-graph.md)

## Objectives
- **Objective 1: single-source shortest distances** with non-negative weights.
- **Objective 2: minimise a path cost that is not a plain sum**, such as the largest edge on the path.
- **Objective 3: shortest path to one target**: stop as soon as the target is taken from the queue.

| # | Problem | Objective |
|---|---|---|
| 1 | Network Delay Time (743) | 1 |
| 2 | Path With Minimum Effort (1631) | 2 |
| 3 | Swim in Rising Water (778) | 2 |
| 4 | Shortest Path in a Grid with Obstacles Elimination (1293) | 3 |

## Idea
Always expand the unvisited node with the smallest known distance. Once a node is taken from the priority queue, its distance is final, because every other path to it must pass through nodes that are already at least as far. Expanding a node relaxes its outgoing edges: if going through it gives a shorter route, record that route.

## Real-life usage
- Navigation: the fastest route between two points on a road network.
- Network routing: the lowest-latency path between two routers (OSPF uses this idea).
- Delivery planning: the quickest route from a depot to each customer.
- Game pathfinding with terrain costs, when every step costs at least zero.

## Why it works
Edge weights are non-negative, so extending a path never makes it shorter. When the smallest tentative distance is removed from the queue, no unexplored path can reach that node more cheaply, because any such path would have to leave the explored set through a node with a larger distance. So the distance is final.

## Limits
- Negative edge weights break the proof. Use Bellman-Ford (page 16).
- Each relaxation pushes an entry; the queue can hold up to E entries. Skip stale entries when they surface.
- For minimax costs, a custom comparator replaces addition with `max`, and the same argument holds.

## Complexity
| Item | Cost |
|---|---|
| Time | O((V + E) log V) with a binary heap |
| Space | O(V + E) |

## Implementation
```java
// Shortest distances from src. g.get(u) lists {v, w} pairs.
static long[] dijkstra(int n, List<List<int[]>> g, int src) {
    long[] dist = new long[n];
    Arrays.fill(dist, Long.MAX_VALUE);
    dist[src] = 0;
    PriorityQueue<long[]> pq = new PriorityQueue<>(Comparator.comparingLong(a -> a[1]));
    pq.offer(new long[]{src, 0});
    while (!pq.isEmpty()) {
        long[] cur = pq.poll();
        int u = (int) cur[0];
        long d = cur[1];
        if (d > dist[u]) continue;                 // stale entry: a shorter one is already done
        for (int[] e : g.get(u)) {
            long nd = d + e[1];
            if (nd < dist[e[0]]) {
                dist[e[0]] = nd;
                pq.offer(new long[]{e[0], nd});
            }
        }
    }
    return dist;
}
```

Distances are `long` so sums cannot overflow. The code only adds to `d` after `d` has been set from a reached node, never to `Long.MAX_VALUE` itself.

## Variants
| Variant | Change | When to use |
|---|---|---|
| Minimax path | replace `d + w` with `Math.max(d, w)` | Path With Minimum Effort |
| Single target | return once the target is polled | one destination only |
| Path reconstruction | store the parent of each node | need the route itself |
| Grid state | state includes remaining resource | obstacles, fuel, keys |

## Pitfalls
- Negative edges break the algorithm. Check the weights first.
- Skip stale heap entries (`d > dist[u]`), or work repeats.
- Adding to `Long.MAX_VALUE` overflows. Only add after the node has a finite distance.

## Recall
<details><summary>Answer</summary>

Why must Dijkstra skip entries where `d > dist[u]`? The heap can hold older, larger distances for a node. They are stale, because a shorter distance was already processed.
</details>
