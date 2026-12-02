# 04 Queue (structure)
Status: `new`
Java tool: see [09 Queue](../1-java-toolkit/09-queue.md)

## Objectives
- **Objective 1: serve items in arrival order** (FIFO).
- **Objective 2: buffer over a fixed capacity** with wrap-around.
- **Objective 3: count events within a time window**.

```
Queue
├── Obj 1: FIFO             → enqueue at back, dequeue at front
├── Obj 2: bounded buffer   → circular indices, (tail + 1) % capacity
└── Obj 3: time window      → enqueue timestamp, drop from front while old
```

| # | Canonical use | Objective |
|---|---|---|
| 1 | Design Circular Queue (622) | 2 |
| 2 | Number of Recent Calls (933) | 3 |
| 3 | Implement Queue using Stacks (232) | 1 |

## Triggers
- Process in arrival order → queue
- Level-by-level traversal, BFS, task scheduling → queue

## Visual
```
enqueue → [ 1 | 2 | 3 | 4 ] → dequeue
          back          front

Circular array: head and tail wrap around, so space is reused.
```

## Representation
- FIFO: items added at the back, removed from the front.
- Circular buffer (array with wrap-around) or linked nodes.

## Operations
| Operation | Time |
|---|---|
| enqueue (offer), dequeue (poll), peek | O(1) |
| search | O(n) |

## Pitfalls
- A naive array queue that never wraps wastes space; use a circular buffer or `ArrayDeque`.
- BFS needs a queue; DFS needs a stack.

## Recall
<details><summary>Answer</summary>

Why is BFS implemented with a queue? FIFO processes nodes in order of distance, so the first time a node is reached is its shortest distance (unweighted).
</details>
