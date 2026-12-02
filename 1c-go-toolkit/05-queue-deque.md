# 05 Queue and deque
Status: `new`

## Objectives
- **Objective 1: run BFS** with a slice used as a queue.
- **Objective 2: take from both ends** for sliding-window and monotonic logic.
- **Objective 3: know when `container/list` helps**, mainly for LRU-style moves.

```
Queue and deque
├── Obj 1: BFS queue   → q := []T{start}; x := q[0]; q = q[1:]
├── Obj 2: both ends   → append at back; index for front; pop back with [:n-1]
└── Obj 3: linked list → container/list for O(1) move to front
```

| # | Canonical use | Objective |
|---|---|---|
| 1 | Binary Tree Level Order Traversal (102) | 1 |
| 2 | Sliding Window Maximum (239), monotonic deque | 2 |
| 3 | Rotting Oranges (994), multi-source BFS | 1 |

## Triggers
- Level by level, or shortest steps in an unweighted graph → queue
- Add at one end, remove at either end, window max → deque
- Need O(1) removal from the middle, or move to the front → `container/list`

## Visual
```
q slice:  [A B C D E]
dequeue:  x := q[0]; q = q[1:]       (no element moves)
enqueue:  q = append(q, x)
```

## Code template
```go
// BFS queue
q := []int{start}
for len(q) > 0 {
    cur := q[0]
    q = q[1:]
    for _, nxt := range neighbours(cur) {
        q = append(q, nxt)
    }
}

// Monotonic deque for a sliding window maximum
dq := []int{}                       // indices; front is dq[0]
for i, x := range nums {
    for len(dq) > 0 && nums[dq[len(dq)-1]] <= x {
        dq = dq[:len(dq)-1]         // pop back
    }
    dq = append(dq, i)
    if dq[0] <= i-k {
        dq = dq[1:]                 // drop the front index that left the window
    }
}
```

## Complexity
| Operation | Time |
|---|---|
| `append` at the back | O(1) amortised |
| `q = q[1:]` at the front | O(1) |
| `container/list` move or remove | O(1) |

## Pitfalls
- `q = q[1:]` keeps the old array alive until the slice is reallocated. This is fine for interviews.
- Popping the back: `dq = dq[:len(dq)-1]`. Check the length first, or it panics on an empty slice.
- `container/list` values are `any` and need a type assertion, which slows code and clutters it. Use it only when you need linked-list behaviour.

## Recall
How do you pop the front of a slice used as a queue, and what does it cost?

<details><summary>Answer</summary>

Read `x := q[0]` and then set `q = q[1:]`. It moves the start of the slice forward in O(1). No element is copied, because the underlying array stays in place.
</details>
