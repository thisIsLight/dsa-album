# 01 Arrays
Status: `new`

## Objectives
- **Objective 1: read and update by index** in O(1).
- **Objective 2: build fixed-size tables**: dp arrays, count arrays, grids.
- **Objective 3: walk a 2D grid** and its neighbours.

```
Arrays
├── Obj 1: index access        → a[i], a[i] = x
├── Obj 2: fixed tables        → new int[n + 1], new int[26], new int[r][c]
└── Obj 3: grid walk           → nested loops, DIRS for four neighbours
```

| # | Canonical use | Objective |
|---|---|---|
| 1 | Two Sum (1), array as index map | 1 |
| 2 | Spiral Matrix (54) | 3 |
| 3 | Set Matrix Zeroes (73) | 3 |
| 4 | Climbing Stairs (70), dp table | 2 |

## Triggers
- Fixed size known up front, index-based access → array
- Need fast random access by position → array
- Two-dimensional grid → `int[][]` (jagged rows allowed)

## Visual
```
int[] a = {4, 7, 1, 9}     contiguous memory

index:  0   1   2   3
value: [4] [7] [1] [9]     a[2] → address = base + 2 * 4 bytes
length = 4 (field, not method)

int[][] g = new int[3][4]  3 rows, each an int[4]; rows can differ in length
```

## Java template
```java
int[] a = new int[n];                  // zero-filled
int[] b = {1, 2, 3};
int[][] grid = new int[rows][cols];
int len = a.length;                    // field, no ()
int[] copy = Arrays.copyOf(a, a.length);

for (int i = 0; i < a.length; i++) { }
for (int v : a) { }                    // read-only pass

// 2D traversal
for (int r = 0; r < grid.length; r++)
    for (int c = 0; c < grid[0].length; c++) { }

// Common directions for grid BFS/DFS
int[][] DIRS = {{1,0},{-1,0},{0,1},{0,-1}};
```

## Complexity
| Operation | Time |
|---|---|
| access `a[i]` | O(1) |
| update `a[i] = x` | O(1) |
| search (unsorted) | O(n) |
| insert/delete in middle | O(n) (shift) |
| length | O(1) |
| space | O(n) |

## Pitfalls
- `arr.length` (field) vs `str.length()` (method) vs `list.size()` (method).
- Arrays are fixed size; there is no `add`.
- `int[] b = a;` copies the reference, not the values. Use `a.clone()` or `Arrays.copyOf`.
- `new int[rows][cols]` is zero-filled; `Integer[]` defaults to `null`.
- Off-by-one: last valid index is `length - 1`.

## Recall
<details><summary>Answer</summary>

How do you copy an array so that changing the copy does not change the original? `Arrays.copyOf(a, a.length)` or `a.clone()`. Plain assignment copies only the reference.
</details>
