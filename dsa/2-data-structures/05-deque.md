# 05 Deque (structure)
Status: `new`
Java tool: see [10 Deque](../1-java-toolkit/10-deque.md)

## Objectives
- **Objective 1: add and remove at both ends** in O(1).
- **Objective 2: keep a sorted candidate list** that changes at one end (monotonic deque).
- **Objective 3: serve as a stack and a queue** in one structure.

```
Deque
├── Obj 1: both ends        → add/poll at front and back
├── Obj 2: candidate list   → drop dominated items from the back
└── Obj 3: dual role        → stack at one end, queue across both
```

| # | Canonical use | Objective |
|---|---|---|
| 1 | Sliding Window Maximum (239) | 2 |
| 2 | Design Circular Deque (641) | 1 |
| 3 | Design Circular Queue (622), deque view | 3 |

## Triggers
- Add/remove at both ends → deque
- Sliding window max/min, 0-1 BFS, monotonic queue → deque

## Visual
```
front ← [ a | b | c | d ] → back
addFirst/pollFirst        addLast/pollLast
```

## Representation
- Double-ended queue: a circular array or doubly linked list.
- Both ends are O(1).

## Operations
| Operation | Time |
|---|---|
| addFirst, addLast, pollFirst, pollLast | O(1) amortized |
| peekFirst, peekLast | O(1) |
| search | O(n) |

## Pitfalls
- A deque can act as both stack and queue; be consistent about which end you use.

## Recall
<details><summary>Answer</summary>

Which end does a deque's `push` use in Java's `ArrayDeque`? The head (front).
</details>
