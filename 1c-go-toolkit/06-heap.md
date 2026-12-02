# 06 Heap (container/heap)
Status: `new`

## Objectives
- **Objective 1: get the smallest or largest item** repeatedly.
- **Objective 2: keep the best k items** while scanning a stream.
- **Objective 3: merge sorted sources** with a heap of current heads.

Go's `container/heap` gives the algorithm, but you must implement five methods on your type. Write that once, then reuse it.

```
Heap
├── Obj 1: best item  → heap.Pop(h) returns the minimum by Less
├── Obj 2: top k     → heap of size k; pop when it grows past k
└── Obj 3: merge     → push one entry per list head with its index
```

| # | Canonical use | Objective |
|---|---|---|
| 1 | Kth Largest Element in a Stream (703), size k | 2 |
| 2 | Merge k Sorted Lists (23), heap of heads | 3 |
| 3 | Task Scheduler (621), max count | 1 |

## Triggers
- Need the minimum or maximum again and again → heap
- Need the k largest or smallest → heap of size k
- Merge several sorted sources → heap of current heads

## Visual
```
array form of a min-heap:
        1
      /   \
     3     2
    / \
   7   5
children of i are 2i+1 and 2i+2
```

## Code template
```go
import "container/heap"

// Min-heap of ints
type IntHeap []int

func (h IntHeap) Len() int           { return len(h) }
func (h IntHeap) Less(i, j int) bool { return h[i] < h[j] } // flip for a max-heap
func (h IntHeap) Swap(i, j int)      { h[i], h[j] = h[j], h[i] }
func (h *IntHeap) Push(x any)        { *h = append(*h, x.(int)) }
func (h *IntHeap) Pop() any {
    old := *h
    n := len(old)
    x := old[n-1]
    *h = old[:n-1]
    return x
}

// Usage
h := &IntHeap{5, 2, 8}
heap.Init(h)
heap.Push(h, 3)
smallest := heap.Pop(h).(int)     // type assertion: Pop returns any
top := (*h)[0]                    // peek without removing
```

## Complexity
| Operation | Time |
|---|---|
| `heap.Push` | O(log n) |
| `heap.Pop` | O(log n) |
| peek `(*h)[0]` | O(1) |
| top k of n items with heap size k | O(n log k) |

## Pitfalls
- `Push` and `Pop` belong to `*IntHeap` (pointer receiver). Call them through `heap.Push(h, x)`, never on `h` directly.
- `Pop` returns `any`. Write `.(int)` to get the value back.
- `Less` decides the order: `h[i] > h[j]` gives a max-heap.
- Use `heap.Init` once if you build the heap from a slice of values.

## Recall
How do you turn the min-heap in this page into a max-heap?

<details><summary>Answer</summary>

Change `Less` to `return h[i] > h[j]`. The heap keeps the item that `Less` ranks first at the top, so reversing the comparison brings the largest value to the front.
</details>
