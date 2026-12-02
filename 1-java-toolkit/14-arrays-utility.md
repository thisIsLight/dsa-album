# 14 Arrays utility
Status: `new`

## Objectives
- **Objective 1: sort arrays and interval lists**, primitive or with a comparator.
- **Objective 2: fill and copy state arrays** for dp or visited tables.
- **Objective 3: binary search a sorted array** and read the insertion point.

```
Arrays utility
├── Obj 1: sort          → sort(a), sort(a, cmp)
├── Obj 2: fill / copy   → fill(dp, -1), copyOf, copyOfRange
└── Obj 3: search        → binarySearch, −(insertion) − 1 if missing
```

| # | Canonical use | Objective |
|---|---|---|
| 1 | Merge Intervals (56) | 1 |
| 2 | Search Insert Position (35) | 3 |
| 3 | Largest Number (179) | 1 |
| 4 | Climbing Stairs (70), dp fill | 2 |

## Triggers
- Sort an array → `Arrays.sort`
- Fill, copy, compare arrays → `Arrays.fill`, `copyOf`, `equals`
- Binary search on a sorted array → `Arrays.binarySearch`
- Print an array for debugging → `Arrays.toString` / `deepToString`

## Visual
```
int[] a = {5, 2, 8, 1}
Arrays.sort(a)          → [1, 2, 5, 8]          in place
Arrays.binarySearch(a, 5) → 2
Arrays.binarySearch(a, 3) → -(2) - 1 = -3       insertion point 2
Arrays.copyOf(a, 6)     → [1, 2, 5, 8, 0, 0]
```

## Java template
```java
Arrays.sort(a);                              // primitives: dual-pivot quicksort
Arrays.sort(objs);                           // objects: stable TimSort
Arrays.sort(a, from, to);                    // sort a range [from, to)
Arrays.sort(intervals, Comparator.comparingInt(x -> x[0]));
Arrays.fill(dp, -1);                         // set all elements
Arrays.fill(row, 0, 3, 7);                   // range [0, 3) = 7
int[] c = Arrays.copyOf(a, a.length);
int[] part = Arrays.copyOfRange(a, 1, 4);    // [1, 4)
Arrays.equals(a, b);                         // content equality
Arrays.deepEquals(g1, g2);                   // 2D
Arrays.toString(a);
Arrays.deepToString(grid);
int idx = Arrays.binarySearch(a, key);       // a must be sorted
List<Integer> view = Arrays.asList(1, 2, 3); // fixed-size view
```

## Complexity
| Operation | Time |
|---|---|
| `sort` | O(n log n) |
| `binarySearch` | O(log n) |
| `fill`, `copyOf`, `equals`, `toString` | O(n) |

## Pitfalls
- `Arrays.sort(int[])` is not stable, but for primitives that does not matter. `Arrays.sort(Integer[])` and object arrays are stable.
- `binarySearch` on an unsorted array returns an undefined result.
- If the value is absent, `binarySearch` returns `-(insertionPoint) - 1`. Do not treat negative as "not found" without checking.
- `Arrays.asList(int[])` returns `List<int[]>` with one element, not a list of ints. Use `Integer[]`.
- `Arrays.toString` on a 2D array prints references. Use `deepToString`.
- Sorting `int[]` with a comparator is not possible. Use `Integer[]` or `int[][]` for comparators.

## Recall
<details><summary>Answer</summary>

What does `Arrays.binarySearch` return when the key is missing, and how do you get the insertion point? It returns `-(insertionPoint) - 1`. So the insertion point is `-result - 1`.
</details>
