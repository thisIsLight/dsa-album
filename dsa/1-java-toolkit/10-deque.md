# 10 Deque
Status: `new`

## Objectives
- **Objective 1: add and remove at both ends** in O(1).
- **Objective 2: maintain a monotonic window** of candidates.
- **Objective 3: 0-1 BFS** with front and back insertion.

```
Deque
├── Obj 1: both ends       → offerFirst / offerLast, pollFirst / pollLast
├── Obj 2: monotonic       → pop back while worse, front is the answer
└── Obj 3: 0-1 weights     → weight 0 to front, weight 1 to back
```

| # | Canonical use | Objective |
|---|---|---|
| 1 | Sliding Window Maximum (239) | 2 |
| 2 | Design Circular Deque (641) | 1 |
| 3 | Minimum Cost to Make at Least One Valid Path in a Grid (1368) | 3 |

## Triggers
- Operations at both ends: sliding window max, monotonic queue, 0-1 BFS → `Deque`
- Implementation: `ArrayDeque`

## Visual
```
Deque<Integer> dq = new ArrayDeque<>();

addFirst(1)   [1]
addLast(2)    [1, 2]
addFirst(0)   [0, 1, 2]
pollLast()    returns 2  → [0, 1]
peekFirst()   returns 0  (no removal)
```

## Java template
```java
Deque<Integer> dq = new ArrayDeque<>();
dq.offerFirst(x);  dq.offerLast(x);     // safe, return boolean
dq.pollFirst();    dq.pollLast();        // null if empty
dq.peekFirst();    dq.peekLast();        // null if empty

// Monotonic deque: keep indices, values decreasing
while (!dq.isEmpty() && nums[dq.peekLast()] <= nums[i]) dq.pollLast();
dq.offerLast(i);
if (dq.peekFirst() <= i - k) dq.pollFirst();   // drop out-of-window
```

## Complexity
| Operation | Time |
|---|---|
| add/remove/peek at either end | O(1) amortized |
| `contains` | O(n) |

## Pitfalls
- Store indices, not values, when you need to check whether an element has left the window.
- `addFirst`/`addLast` throw on failure; `offerFirst`/`offerLast` return a boolean. `ArrayDeque` is unbounded, so both succeed in practice.
- Null is not allowed in `ArrayDeque`.
- Direction matters: `peekFirst` is the front, `peekLast` is the back.

## Recall
<details><summary>Answer</summary>

In a monotonic deque for sliding-window max, why store indices rather than values? To check whether the front element has fallen out of the window, you compare its index with `i - k`.
</details>
