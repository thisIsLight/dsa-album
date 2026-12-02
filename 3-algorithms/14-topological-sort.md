# 14 Topological Sort
Status: `new`

## Objectives
- **Objective 1: produce a valid order** of tasks that respects every dependency.
- **Objective 2: detect a cycle** in a directed graph.
- **Objective 3: longest path in a DAG**: earliest finish time or longest chain of dependencies.

```
Topological sort
├── Obj 1: valid order          → Kahn's: repeatedly take indegree-0 nodes
├── Obj 2: cycle in directed    → output size < V means a cycle exists
└── Obj 3: longest path in DAG  → process in topological order, relax dp[v] = max(dp[u] + 1)
```

| # | Problem | Objective |
|---|---|---|
| 1 | Course Schedule (207) | 2 |
| 2 | Course Schedule II (210) | 1 |
| 3 | Parallel Courses (1136) | 3 |
| 4 | Longest Increasing Path in a Matrix (329) | 3 |

## Triggers
- Tasks with dependencies, course schedule, build order → topological sort
- Detect a cycle in a directed graph → topological sort (Kahn's algorithm)

## Visual
```
Edges: 1→2, 1→3, 2→4, 3→4

indegree: 1:0  2:1  3:1  4:2
Kahn queue: [1] → output 1, reduce 2 and 3 → [2, 3]
output 2 → reduce 4 (indeg 1); output 3 → reduce 4 (indeg 0) → [4]
order: 1 2 3 4

If the output has fewer than V nodes, the graph has a cycle.
```

## Java template
```java
int[] indeg = new int[n];
for (int u = 0; u < n; u++) for (int v : adj.get(u)) indeg[v]++;
Queue<Integer> q = new ArrayDeque<>();
for (int i = 0; i < n; i++) if (indeg[i] == 0) q.offer(i);
List<Integer> order = new ArrayList<>();
while (!q.isEmpty()) {
    int u = q.poll();
    order.add(u);
    for (int v : adj.get(u)) if (--indeg[v] == 0) q.offer(v);
}
boolean hasCycle = order.size() < n;
```

## Complexity
Time O(V + E), space O(V + E).

## Pitfalls
- A topological order is not unique; any valid order is accepted unless the problem says otherwise.
- Count indegree on the directed graph; undirected graphs have no topological order.
- Cycle check is the output size, not a visited flag.

## Recall
<details><summary>Answer</summary>

How does Kahn's algorithm detect a cycle? If fewer than V nodes are output, the remaining nodes never reach indegree 0, so a cycle blocks them.
</details>
