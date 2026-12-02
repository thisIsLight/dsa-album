# 08 Sorting and comparators
Status: `new`

## Objectives
- **Objective 1: sort numbers correctly** with a numeric comparator.
- **Objective 2: sort by several keys** with a fallback comparison.
- **Objective 3: sort intervals and pairs** before a greedy or sweep pass.

```
Sorting
├── Obj 1: numbers     → (a, b) => a - b
├── Obj 2: many keys   → (a, b) => a[0] - b[0] || b[1] - a[1]
└── Obj 3: intervals   → sort by start, then sweep
```

| # | Canonical use | Objective |
|---|---|---|
| 1 | Merge Intervals (56), sort by start | 3 |
| 2 | Largest Number (179), custom string order | 2 |
| 3 | Meeting Rooms II (253), sort starts and ends | 1 |

## Triggers
- Need order → `sort` with an explicit comparator
- Sort by one field, then another → `a[0] - b[0] || a[1] - b[1]`
- Intervals or events → sort by start (or end), then sweep

## Visual
```
[[3,4], [1,2], [1,5]]  sort by first, then second desc
→ [[1,5], [1,2], [3,4]]
```

## Code template
```js
nums.sort((a, b) => a - b);                       // ascending numbers
nums.sort((a, b) => b - a);                       // descending numbers

intervals.sort((p, q) => p[0] - q[0] || q[1] - p[1]);

// Strings: compare with < and >, not localeCompare, for predictable order
words.sort((a, b) => (a < b ? -1 : a > b ? 1 : 0));

// Sort a copy when the input must stay the same
const sorted = [...nums].sort((a, b) => a - b);
```

## Complexity
| Operation | Time |
|---|---|
| `sort` on n items | O(n log n) |
| sort then one scan | O(n log n) total |

## Pitfalls
- No comparator means text order: `[10, 2].sort()` gives `[10, 2]`. Always pass a numeric comparator.
- `sort` mutates the array in place and returns it. Copy first if the caller needs the original.
- Subtraction comparators are fine for numbers in the safe range. For values that can be huge, compare with `<` and `>`.
- The sort is stable in modern engines, so equal keys keep their order.

## Recall
How do you sort an array of `[start, end]` intervals by start, then by end descending?

<details><summary>Answer</summary>

`intervals.sort((p, q) => p[0] - q[0] || q[1] - p[1])`. If the starts differ the first subtraction is non-zero and decides. If they are equal, `||` falls through to the second comparison, which sorts ends from high to low.
</details>
