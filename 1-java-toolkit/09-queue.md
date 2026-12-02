# 09 Queue
Status: `new`

## Objectives
- **Objective 1: process in arrival order** (FIFO).
- **Objective 2: traverse level by level** with a size snapshot.
- **Objective 3: manage a BFS frontier** with a visited marker.

```
Queue
├── Obj 1: FIFO        → offer at back, poll at front
├── Obj 2: levels      → size = q.size(), process that many
└── Obj 3: frontier    → mark on enqueue, expand on dequeue
```

| # | Canonical use | Objective |
|---|---|---|
| 1 | Binary Tree Level Order Traversal (102) | 2 |
| 2 | Number of Islands (200) | 3 |
| 3 | Open the Lock (752) | 3 |
| 4 | Design Circular Queue (622) | 1 |

## Triggers
- FIFO order, BFS, level-by-level processing → `Queue`
- Use `ArrayDeque` as the implementation (not `LinkedList`)

## Visual
```
Queue<Integer> q = new ArrayDeque<>();

offer(1)   front → [1]              ← back
offer(2)   front → [1, 2]
offer(3)   front → [1, 2, 3]
poll()     returns 1  → front → [2, 3]
peek()     returns 2  (no removal)
```

## Java template
```java
Queue<Integer> q = new ArrayDeque<>();
q.offer(x);          // add at back (returns boolean; add() throws on failure)
q.poll();            // remove front, null if empty
q.peek();            // look at front, null if empty
q.isEmpty();
q.size();

// BFS skeleton
Queue<int[]> bfs = new ArrayDeque<>();
bfs.offer(new int[]{start, 0});       // {node, distance}
while (!bfs.isEmpty()) {
    int[] cur = bfs.poll();
}
```

## Complexity
| Operation | Time |
|---|---|
| `offer`, `poll`, `peek` | O(1) amortized |
| `size`, `isEmpty` | O(1) |
| `contains` | O(n) |

## Pitfalls
- `Queue.add` throws on failure; `offer` returns false. Prefer `offer`.
- `Queue.remove()` throws when empty; `poll()` returns null. Prefer `poll`.
- `ArrayDeque` does not allow null elements. `poll()` returning null means empty, so store only non-null values.
- `LinkedList` also implements Queue but uses more memory per node. Use `ArrayDeque`.

## Recall
<details><summary>Answer</summary>

Which method do you call to remove the front element without throwing on an empty queue? `poll()`. `remove()` throws; `poll()` returns null.
</details>
