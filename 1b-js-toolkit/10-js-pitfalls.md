# 10 JavaScript pitfalls checklist
Status: `new`

## Objectives
- **Objective 1: avoid silent type bugs** from coercion and `undefined`.
- **Objective 2: avoid shared references** in arrays and objects.
- **Objective 3: keep stack depth and speed under control** in interview code.

```
Pitfalls
├── Obj 1: types      → ===, Number.isNaN, undefined checks
├── Obj 2: references → Array.from for rows, copy before sort
└── Obj 3: limits     → iterative loops, head index for queues
```

| # | Canonical use | Objective |
|---|---|---|
| 1 | Any problem with a grid (200, 994) | 2 |
| 2 | Any BFS (102, 127) | 3 |
| 3 | Any counting problem (242, 1) | 1 |

## Triggers
- Writing a grid or dp table → check rows are separate
- Writing a queue → no `shift()` on big inputs
- Comparing values → `===`, never `==`

## Visual
```
Before you submit, check:
[ ] === everywhere          [ ] sort with comparator
[ ] Array.from for rows     [ ] head index for BFS
[ ] ?? for missing counts   [ ] BigInt for big products
[ ] iterative for deep work [ ] return on every path
```

## Code template
```js
// Checklist as a snippet
const counts = new Map();
counts.set(k, (counts.get(k) ?? 0) + 1);   // no undefined + 1 = NaN

const grid = Array.from({ length: r }, () => new Array(c).fill(0));
nums.sort((a, b) => a - b);
```

## Complexity
Pitfalls do not change complexity, but each one can turn an O(n) solution into an O(n^2) one or a correct answer into a wrong one.

## Pitfalls
- `undefined + 1` is `NaN`, and `NaN` spreads silently through a sum. Default missing values with `?? 0`.
- Deep recursion can exceed the call stack (roughly 10,000 frames in many engines). Use an explicit stack for depth in the tens of thousands.
- `arr.includes(NaN)` is true, but `arr.indexOf(NaN)` is -1. Know which one you call.
- `for...in` on an array gives string indices. Use `for...of` or an indexed loop.

## Recall
Name three checks you run on a JavaScript solution before submitting.

<details><summary>Answer</summary>

Use `===` for comparisons, pass a numeric comparator to `sort`, and build grids with `Array.from` so rows are separate. Also use a head index for queues and `?? 0` for missing counts. Any three of these are a good answer.
</details>
