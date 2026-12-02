# 08 Sorting
Status: `new`

## Objectives
- **Objective 1: sort numbers and strings** with the standard library.
- **Objective 2: sort by several keys** with one comparison function.
- **Objective 3: sort intervals and pairs** before a greedy or sweep pass.

```
Sorting
├── Obj 1: plain values → sort.Ints, sort.Strings
├── Obj 2: many keys    → slices.SortFunc, cmp returns negative, zero or positive
└── Obj 3: intervals    → sort by start, then sweep
```

| # | Canonical use | Objective |
|---|---|---|
| 1 | Merge Intervals (56), sort by start | 3 |
| 2 | Largest Number (179), custom string order | 2 |
| 3 | Meeting Rooms II (253), sort starts and ends | 1 |

## Triggers
- Plain ints or strings → `sort.Ints` or `sort.Strings`
- Sort by one field then another → comparator
- Intervals or events → sort by start (or end), then sweep

## Visual
```
[[3,4], [1,2], [1,5]]  sort by first, then second descending
→ [[1,5], [1,2], [3,4]]
```

## Code template
```go
import (
    "slices"
    "sort"
)

sort.Ints(nums)                               // ascending
sort.Sort(sort.Reverse(sort.IntSlice(nums)))  // descending

// Intervals: by start, then end descending (Go 1.21+)
slices.SortFunc(iv, func(a, b []int) int {
    if a[0] != b[0] {
        return a[0] - b[0]
    }
    return b[1] - a[1]
})

// Older style with sort.Slice (not stable)
sort.Slice(iv, func(i, j int) bool { return iv[i][0] < iv[j][0] })
```

## Complexity
| Operation | Time |
|---|---|
| sort of n items | O(n log n) |
| sort then one scan | O(n log n) total |

## Pitfalls
- `sort.Slice` is not stable. Use `sort.SliceStable` when equal keys must keep their order.
- Subtraction in a comparator (`a[0] - b[0]`) is fine for small ints. For values that may overflow, compare with `<` and `>` and return -1, 0 or 1.
- Sorting a slice sorts the caller's data in place. Copy first if the input must stay the same.
- Check the Go version on your judge: `slices` needs Go 1.21 or later.

## Recall
How do you sort intervals by start, and by end descending when starts are equal?

<details><summary>Answer</summary>

Use `slices.SortFunc` with a comparator that returns `a[0] - b[0]` when the starts differ, and `b[1] - a[1]` when they are equal. The comparator's sign decides the order, so the first non-zero result wins.
</details>
