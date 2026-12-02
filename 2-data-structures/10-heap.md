# 10 Heap
Status: `new`
Java tool: see [11 PriorityQueue](../1-java-toolkit/11-priorityqueue.md)

## Objectives
- **Objective 1: extract the min or max** repeatedly.
- **Objective 2: maintain a running top K** over a stream.
- **Objective 3: maintain a running median** with two heaps.

```
Heap
├── Obj 1: extreme          → peek O(1), extract O(log n)
├── Obj 2: top K            → heap of size K, evict the extreme
└── Obj 3: median           → max-heap low half, min-heap high half
```

| # | Canonical use | Objective |
|---|---|---|
| 1 | Kth Largest Element in an Array (215) | 2 |
| 2 | Merge K Sorted Lists (23) | 1 |
| 3 | Find Median from Data Stream (295) | 3 |

## Triggers
- Repeatedly get min or max → heap
- Top K, merge K sorted, running median → heap

## Visual
```
Min-heap (complete binary tree, parent ≤ children)

            1
          /   \
         3     2
        / \   /
       7   4 5

Array:  [1, 3, 2, 7, 4, 5]
parent(i) = (i-1)/2, children 2i+1 and 2i+2
```

## Representation
- Complete binary tree stored in an array (no pointers).
- Heap property: min-heap: parent ≤ children; max-heap: parent ≥ children.
- Root is always the min (or max).

## Operations
| Operation | Time |
|---|---|
| peek (root) | O(1) |
| insert (sift up) | O(log n) |
| extract min (sift down) | O(log n) |
| build from array | O(n) |

## Pitfalls
- A heap is not sorted; only the root is guaranteed min.
- Searching for an arbitrary element is O(n).

## Recall
<details><summary>Answer</summary>

Why is building a heap from an array O(n) rather than O(n log n)? Most nodes are near the bottom and sift down only a short distance; the sum of those costs is linear.
</details>
