# 08 TreeSet
Status: `new`

## Objectives
- **Objective 1: unique elements in sorted order**.
- **Objective 2: nearest-element queries** under a bound: floor, ceiling, higher, lower.
- **Objective 3: repeatedly remove the extreme**: pollFirst, pollLast.

```
TreeSet
├── Obj 1: sorted unique   → add, iterate in order
├── Obj 2: nearest bound   → ceiling(x) for "≥ x", floor(x) for "≤ x"
└── Obj 3: extremes        → pollFirst, pollLast
```

| # | Canonical use | Objective |
|---|---|---|
| 1 | Contains Duplicate III (220) | 2 |
| 2 | Data Stream as Disjoint Intervals (352) | 1 |
| 3 | Find K Closest Elements (658), nearest values in a sorted set | 2 |

## Triggers
- Unique sorted elements → `TreeSet`
- Nearest element ≤ or ≥ x → `floor` / `ceiling`
- Repeatedly remove the min or max → `pollFirst` / `pollLast`

## Visual
```
TreeSet = TreeMap with dummy values. Sorted, unique, red-black tree.

set = {5, 12, 18, 30}
first() → 5          last() → 30
floor(15) → 12       ceiling(15) → 18
higher(18) → 30      lower(5) → null
```

## Java template
```java
TreeSet<Integer> ts = new TreeSet<>();
ts.add(x);
ts.contains(x);
ts.remove(x);
ts.first();  ts.last();                 // throws if empty
ts.floor(x); ts.ceiling(x);             // ≤ x, ≥ x, or null
ts.lower(x); ts.higher(x);              // < x, > x, or null
ts.pollFirst();  ts.pollLast();         // remove and return, or null
ts.headSet(x);   ts.tailSet(x);
```

## Complexity
| Operation | Time |
|---|---|
| `add`, `remove`, `contains` | O(log n) |
| `floor`, `ceiling`, `first`, `last` | O(log n) |
| iteration | O(n) |

## Pitfalls
- A comparator that returns 0 for distinct elements makes them look equal. The second one is silently dropped.
- Comparator overflow: `(a, b) -> a - b` breaks on large ints. Use `Integer.compare(a, b)`.
- `first()` on an empty set throws. `pollFirst()` returns null instead.
- Slower than HashSet. Use it for order queries, not plain membership.

## Recall
<details><summary>Answer</summary>

What is the difference between `first()` and `pollFirst()` on an empty TreeSet? `first()` throws `NoSuchElementException`. `pollFirst()` returns null.
</details>
