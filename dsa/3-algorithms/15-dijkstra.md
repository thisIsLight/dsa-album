# 15 Dijkstra
Status: `new`
Java tool: [PriorityQueue](../1-java-toolkit/11-priorityqueue.md), [Graph](../2-data-structures/12-graph.md)

## Objectives
- **Objective 1: single-source shortest distances** with non-negative weights.
- **Objective 2: minimize a path cost where the cost is not a plain sum**: effort as the maximum edge, or a custom metric.
- **Objective 3: shortest path to a target only**: stop as soon as the target is popped.

```
Dijkstra
├── Obj 1: all distances from src   → relax edges from each popped node
├── Obj 2: custom path cost         → same loop, cost = max(cur, edge) or other monotone rule
└── Obj 3: single target            → return dist when the target is popped
```

| # | Problem | Objective |
|---|---|---|
| 1 | Network Delay Time (743) | 1 |
| 2 | Path With Minimum Effort (1631) | 2 |
| 3 | Swim in Rising Water (778) | 2 |
| 4 | Shortest Path in a Grid with Obstacles Elimination (1293) | 3 |

## Triggers
- Shortest path, weighted, all weights ≥ 0 → Dijkstra
- Min cost to reach target, network delay, cheapest route → Dijkstra

## Visual
```
src = A.   A→B (4), A→C (1), C→B (2), B→D (5)

pop A (0): relax B=4, C=1
pop C (1): relax B=min(4, 1+2)=3
pop B (3): relax D=8
pop D (8)
dist: A0 C1 B3 D8
```

## Java template
```java
int[] dist = new int[n];
Arrays.fill(dist, Integer.MAX_VALUE);
dist[src] = 0;
PriorityQueue<int[]> pq = new PriorityQueue<>((a, b) -> Integer.compare(a[1], b[1]));
pq.offer(new int[]{src, 0});
while (!pq.isEmpty()) {
    int[] cur = pq.poll();
    int u = cur[0], d = cur[1];
    if (d > dist[u]) continue;                     // stale entry (lazy deletion)
    for (int[] e : g.get(u)) {                     // e = {v, w}
        int nd = d + e[1];
        if (nd < dist[e[0]]) {
            dist[e[0]] = nd;
            pq.offer(new int[]{e[0], nd});
        }
    }
}
```

## Complexity
Time O((V + E) log V) with a binary heap. Space O(V + E).

## Pitfalls
- Negative edges break it. Use Bellman-Ford (page 16).
- Skip stale heap entries (`d > dist[u]`), or processing repeats work.
- `Integer.MAX_VALUE + w` overflows; check reachability before adding, or use `long`.

## Recall
<details><summary>Answer</summary>

Why must Dijkstra skip entries where `d > dist[u]`? The heap can hold older, larger distances for a node; those are stale and already superseded.
</details>
