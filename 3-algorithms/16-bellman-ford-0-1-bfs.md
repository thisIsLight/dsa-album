# 16 Bellman-Ford and 0-1 BFS
Status: `new`

## Objectives
- **Objective 1: shortest path with negative edges** (no negative cycle reachable).
- **Objective 2: detect a negative cycle**: one more relaxation pass after V − 1 rounds still improves.
- **Objective 3: shortest path using at most K edges**: relax K + 1 rounds, copying distances per round.
- **Objective 4: shortest path with weights 0 or 1**: 0-1 BFS with a deque.

```
Bellman-Ford / 0-1 BFS
├── Obj 1: negative edges          → Bellman-Ford, V − 1 rounds
├── Obj 2: negative cycle          → extra round still relaxes → cycle
├── Obj 3: at most K edges         → K + 1 rounds, read distances from the previous round
└── Obj 4: weights 0 or 1          → 0-weight edge: push front; 1-weight: push back
```

| # | Problem | Objective |
|---|---|---|
| 1 | Cheapest Flights Within K Stops (787) | 3 |
| 2 | Minimum Cost to Make at Least One Valid Path in a Grid (1368) | 4 |
| 3 | Network Delay Time (743), Bellman-Ford version | 1 |

## Triggers
- Shortest path with negative edges (no negative cycle) → Bellman-Ford
- Negative cycle detection, at most K edges → Bellman-Ford
- Edge weights only 0 or 1 → 0-1 BFS (deque)

## Visual
```
Bellman-Ford: relax every edge V−1 times
edges: S→A (4), S→B (5), B→A (−3)
round 1: A=4, B=5; then B→A: A=min(4, 5−3)=2
round 2: no change → done

0-1 BFS: weight 0 → push front, weight 1 → push back
```

## Java template
```java
// Bellman-Ford
long[] dist = new long[n];
Arrays.fill(dist, Long.MAX_VALUE / 2);
dist[src] = 0;
for (int i = 0; i < n - 1; i++)
    for (int[] e : edges)                           // e = {u, v, w}
        if (dist[e[0]] + e[2] < dist[e[1]]) dist[e[1]] = dist[e[0]] + e[2];
// one more pass: any further improvement → negative cycle

// 0-1 BFS
Deque<Integer> dq = new ArrayDeque<>();
dist[src] = 0; dq.offerFirst(src);
while (!dq.isEmpty()) {
    int u = dq.pollFirst();
    for (int[] e : g.get(u)) {                      // e = {v, w}, w ∈ {0,1}
        if (dist[u] + e[1] < dist[e[0]]) {
            dist[e[0]] = dist[u] + e[1];
            if (e[1] == 0) dq.offerFirst(e[0]); else dq.offerLast(e[0]);
        }
    }
}
```

## Complexity
Bellman-Ford O(V·E). 0-1 BFS O(V + E).

## Pitfalls
- Bellman-Ford with `Long.MAX_VALUE` overflows on addition; use `MAX/2` or check first.
- Negative cycles make shortest paths undefined; detection requires the extra pass.
- 0-1 BFS can re-process nodes; the relaxation check keeps it correct.

## Recall
<details><summary>Answer</summary>

Why does Bellman-Ford run V−1 rounds? A shortest path has at most V−1 edges, and each round fixes at least one more edge on the path.
</details>
