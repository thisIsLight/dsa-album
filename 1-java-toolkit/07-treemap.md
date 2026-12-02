# 07 TreeMap
Status: `new`

## Objectives
- **Objective 1: keep keys in sorted order** and iterate in that order.
- **Objective 2: nearest-key queries**: floor and ceiling of a value.
- **Objective 3: range views and extremes**: headMap, tailMap, first and last keys.

```
TreeMap
├── Obj 1: order            → sorted iteration, firstKey, lastKey
├── Obj 2: nearest          → floorKey(x), ceilingKey(x)
└── Obj 3: ranges           → headMap / tailMap, pollFirstEntry
```

| # | Canonical use | Objective |
|---|---|---|
| 1 | Time Based Key-Value Store (981) | 2 |
| 2 | My Calendar I (729) | 2 |
| 3 | Data Stream as Disjoint Intervals (352) | 3 |

## Triggers
- Keys in sorted order → `TreeMap`
- "Closest key ≤ x" or "≥ x" → `floorKey` / `ceilingKey`
- Range of keys, smallest or largest → `firstKey` / `lastKey`

## Visual
```
TreeMap: red-black tree, sorted by key

            (50)
          /      \
       (20)      (80)
      /   \        \
   (10)  (30)     (90)

firstKey() → 10          lastKey() → 90
floorKey(25) → 20        ceilingKey(25) → 30
```

## Java template
```java
TreeMap<Integer, Integer> tm = new TreeMap<>();
tm.put(k, v);
tm.get(k);
tm.firstKey();  tm.lastKey();           // throws if empty
tm.floorKey(x);    // largest key ≤ x, or null
tm.ceilingKey(x);  // smallest key ≥ x, or null
tm.lowerKey(x);    // largest key < x
tm.higherKey(x);   // smallest key > x
tm.pollFirstEntry();                    // remove and return min entry
tm.headMap(x);  tm.tailMap(x);          // views, sorted

// Sorted iteration
for (Map.Entry<Integer, Integer> e : tm.entrySet()) { }
```

## Complexity
| Operation | Time |
|---|---|
| `put`, `get`, `remove` | O(log n) |
| `floorKey`, `ceilingKey`, `firstKey`, `lastKey` | O(log n) |
| iteration | O(n) |
| space | O(n) |

## Pitfalls
- Slower than HashMap (O(log n) vs O(1)). Use it only when you need order.
- `firstKey()` on an empty map throws `NoSuchElementException`. Check `isEmpty()` first.
- `floorKey` / `ceilingKey` return `null` when no such key exists. Check for null.
- Keys need a consistent `compareTo` or a `Comparator`. Null keys are not allowed.

## Recall
<details><summary>Answer</summary>

Given keys {10, 20, 30, 50}, what do `floorKey(25)` and `ceilingKey(25)` return? `20` and `30`.
</details>
