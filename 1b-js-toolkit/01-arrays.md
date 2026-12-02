# 01 Arrays
Status: `new`

## Objectives
- **Objective 1: read and update by index** in O(1).
- **Objective 2: build fixed-size tables**: dp arrays, count arrays, grids.
- **Objective 3: walk a 2D grid** and its neighbours.

```
Arrays
├── Obj 1: index access   → a[i], a[i] = x
├── Obj 2: fixed tables   → new Array(n + 1).fill(0), new Array(26).fill(0)
└── Obj 3: grid walk      → nested loops, DIRS for four neighbours
```

| # | Canonical use | Objective |
|---|---|---|
| 1 | Two Sum (1), array as index map | 1 |
| 2 | Spiral Matrix (54) | 3 |
| 3 | Set Matrix Zeroes (73) | 3 |
| 4 | Climbing Stairs (70), dp table | 2 |

## Triggers
- Size known up front, access by position → array
- Need a count per letter or per small value → `new Array(26).fill(0)`
- Two-dimensional grid → `Array.from` of rows, never `fill` with a row

## Visual
```
const a = [4, 7, 1, 9]     one object; a[0] is the first slot
index:   0   1   2   3
value:   4   7   1   9
a.length = 4, a[4] is undefined (no error)
```

## Code template
```js
const a = [4, 7, 1, 9];
a[2] = 5;                                   // O(1) write

const dp = new Array(n + 1).fill(0);        // fixed table of numbers
const count = new Array(26).fill(0);        // letter counts
const grid = Array.from({ length: r }, () => new Array(c).fill(0)); // separate rows

const DIRS = [[1, 0], [-1, 0], [0, 1], [0, -1]];
for (const [dr, dc] of DIRS) {
  const nr = r + dr, nc = c + dc;
  if (nr < 0 || nr >= rows || nc < 0 || nc >= cols) continue;
}

a.sort((x, y) => x - y);                    // numeric sort; default sort compares text
```

## Complexity
| Operation | Time |
|---|---|
| read or write by index | O(1) |
| push and pop at the end | O(1) amortised |
| unshift, shift, splice in the middle | O(n) |
| sort | O(n log n) |

## Pitfalls
- `arr.sort()` with no comparator sorts as text: `[10, 9, 1]` becomes `[1, 10, 9]`. Always pass `(a, b) => a - b`.
- `new Array(r).fill([])` puts the same row object in every slot. Use `Array.from` with a function.
- `arr[arr.length]` is `undefined`, not an error. Check bounds yourself.
- `shift()` is O(n). Use a head index for queues (see the queue page).

## Recall
How do you create a 3 by 4 grid of zeros in JavaScript without shared rows?

<details><summary>Answer</summary>

`const grid = Array.from({ length: 3 }, () => new Array(4).fill(0));`. The function runs once per row, so each row is a new array. `new Array(3).fill(new Array(4).fill(0))` shares one row across all three.
</details>
