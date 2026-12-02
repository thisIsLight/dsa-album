# 05 Queue and deque
Status: `new`

## Objectives
- **Objective 1: run BFS** with a queue that is O(1) per step.
- **Objective 2: take from both ends** for sliding-window and monotonic logic.
- **Objective 3: know why `shift()` is too slow** for large queues.

```
Queue and deque
├── Obj 1: BFS queue    → array plus a head index, never shift()
├── Obj 2: both ends    → push and pop at the back; head index at the front
└── Obj 3: avoid shift  → shift() moves every element, O(n)
```

| # | Canonical use | Objective |
|---|---|---|
| 1 | Binary Tree Level Order Traversal (102) | 1 |
| 2 | Sliding Window Maximum (239), monotonic deque | 2 |
| 3 | Rotting Oranges (994), multi-source BFS | 1 |

## Triggers
- Level by level, or shortest steps in an unweighted graph → queue
- Add at one end, remove at either end, window max → deque
- Last-in first-out → stack (see the stack page)

## Visual
```
queue array:  [A, B, C, D, E]     head = 0
dequeue:      take q[head], head++   (no element moves)
enqueue:      q.push(x)              (appends at the end)
```

## Code template
```js
// BFS queue with a head index (O(1) dequeue)
const q = [start];
let head = 0;
while (head < q.length) {
  const cur = q[head++];
  for (const nxt of neighbours(cur)) q.push(nxt);
}

// Deque for a sliding window: indices with decreasing values
const dq = [];                     // back = dq[dq.length - 1]; front = dq[head]
let head2 = 0;
for (let i = 0; i < nums.length; i++) {
  while (dq.length > head2 && nums[dq[dq.length - 1]] <= nums[i]) dq.pop();
  dq.push(i);
  if (dq[head2] <= i - k) head2++;   // drop index that left the window
}
```

## Complexity
| Operation | Time |
|---|---|
| enqueue (`push`) | O(1) amortised |
| dequeue with head index | O(1) |
| `shift()` | O(n) |
| `unshift()` at the front | O(n) |

## Pitfalls
- `q.shift()` looks simple but costs O(n) per call. A BFS on 10^5 nodes becomes slow. Use a head index.
- Once the head index passes half the array, memory is not reclaimed. That is fine for interview work.
- Forgetting to check `head < q.length` in BFS reads `undefined` at the end.
- Mixing the front index and `pop()` on an empty window is a bug; check size first.

## Recall
Why do you use an index instead of `shift()` for a BFS queue in JavaScript?

<details><summary>Answer</summary>

`shift()` removes the first element and moves every other element one slot left, which is O(n). Keeping a `head` index and reading `q[head++]` removes the front in O(1) and leaves the array in place.
</details>
