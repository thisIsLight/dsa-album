# 13 Comparator
Status: `new`

## Objectives
- **Objective 1: sort by one key** on objects or arrays.
- **Objective 2: sort by several keys**: `thenComparing` chains and reversed keys.
- **Objective 3: supply an ordering** to heaps, trees, and sorts.

```
Comparator
├── Obj 1: one key          → comparingInt(x -> x[0])
├── Obj 2: several keys     → .thenComparingInt(x -> x[1])
└── Obj 3: heap / tree      → new PriorityQueue<>(comparator)
```

| # | Canonical use | Objective |
|---|---|---|
| 1 | Merge Intervals (56) | 1 |
| 2 | Largest Number (179) | 1 |
| 3 | Custom Sort String (791) | 2 |
| 4 | Top K Frequent Elements (347), heap comparator | 3 |

## Triggers
- Sort objects or arrays by a non-natural order → `Comparator`
- Multi-key sort (by score, then by name) → `thenComparing`
- Priority queue or TreeMap with custom order → pass a `Comparator`

## Visual
```
Input:  [(bob, 20), (ann, 30), (cat, 20)]
sort by age ascending, then name ascending:

Comparator.comparingInt(p -> p.age)
          .thenComparing(p -> p.name)

Output: [(bob, 20), (cat, 20), (ann, 30)]
```

## Java template
```java
// Lambda: (a, b) returns negative, zero, or positive
Comparator<int[]> byFirst = (a, b) -> Integer.compare(a[0], b[0]);

// Idiomatic chain
Arrays.sort(intervals, Comparator.comparingInt(a -> a[0]));
Arrays.sort(intervals, Comparator.comparingInt((int[] a) -> a[0])
                                 .thenComparingInt(a -> a[1]));

// Reverse
list.sort(Comparator.reverseOrder());
list.sort(Comparator.comparingInt(a -> a).reversed());

// Strings: by length, then alphabetically
words.sort(Comparator.comparingInt(String::length).thenComparing(Comparator.naturalOrder()));
```

## Complexity
Comparison is O(1). Sorting with a comparator: O(n log n) comparisons.

## Pitfalls
- `(a, b) -> a - b` overflows. Use `Integer.compare(a, b)` or `comparingInt`.
- `comparingInt(a -> a).reversed()` may not compile due to type inference. Write the type: `Comparator.comparingInt((Integer a) -> a).reversed()`, or use `reverseOrder()`.
- `reversed()` must come after the key extractor, not before.
- Lambdas with `int[]` need an explicit type in a chain: `(int[] a) -> a[0]`.

## Recall

Sort `int[][] intervals` by start ascending, then end descending, in one line.

<details><summary>Answer</summary>

`Arrays.sort(intervals, Comparator.comparingInt((int[] a) -> a[0]).thenComparingInt(a -> -a[1]));` (negating end avoids overflow-prone subtraction.)
</details>
