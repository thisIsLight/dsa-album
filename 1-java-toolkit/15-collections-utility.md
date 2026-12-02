# 15 Collections utility
Status: `new`

## Objectives
- **Objective 1: rearrange lists in place**: reverse, swap, rotate, shuffle.
- **Objective 2: find extremes and counts**: max, min, frequency.
- **Objective 3: expose read-only views** so callers cannot mutate state.

```
Collections utility
├── Obj 1: rearrange      → reverse, swap, rotate
├── Obj 2: extremes       → max, min, frequency
└── Obj 3: safe views     → unmodifiableList, emptyList
```

| # | Canonical use | Objective |
|---|---|---|
| 1 | Next Permutation (31), swap and reverse | 1 |
| 2 | Rotate Array (189), Collections.rotate | 1 |
| 3 | Ransom Note (383), frequency | 2 |

## Triggers
- Sort a List → `Collections.sort`
- Largest or smallest in a collection → `Collections.max` / `min`
- Reverse, swap, count → `reverse`, `swap`, `frequency`
- Read-only view to protect data → `unmodifiableList`

## Visual
```
List<Integer> l = [3, 1, 4, 1, 5]
Collections.sort(l)            → [1, 1, 3, 4, 5]
Collections.frequency(l, 1)    → 2
Collections.max(l)             → 5
Collections.swap(l, 0, 4)      → [5, 1, 3, 4, 1]
Collections.reverse(l)         → in place
```

## Java template
```java
Collections.sort(list);
Collections.sort(list, Comparator.reverseOrder());
Collections.reverse(list);
Collections.swap(list, i, j);
Collections.max(list);  Collections.min(list);
Collections.frequency(list, x);
Collections.nCopies(3, 0);          // [0, 0, 0] immutable
Collections.emptyList();
Collections.unmodifiableList(list);
Collections.shuffle(list);
```

## Complexity
| Operation | Time |
|---|---|
| `sort` | O(n log n) |
| `reverse`, `swap`, `max`, `min`, `frequency` | O(n) (`swap` O(1) for ArrayList) |
| `nCopies` | O(n) |

## Pitfalls
- `Collections.sort` modifies the list. `List.copyOf` or `new ArrayList<>(list)` makes a copy first.
- `unmodifiableList` is a view. Changes to the underlying list show through it.
- `nCopies` and `emptyList` are immutable. `add` throws.
- `Collections.reverseOrder()` is a comparator, not a list reversal. Use `Collections.reverse` to reverse a list.

## Recall
<details><summary>Answer</summary>

How is `Collections.reverse(list)` different from `Collections.sort(list, Collections.reverseOrder())`? `reverse` flips the current order. `sort` with a reverse comparator reorders by value, which is different if the list is not already sorted.
</details>
