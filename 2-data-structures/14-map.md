# 14 Map (abstract)
Status: `new`
Java tool: see [05 HashMap](../1-java-toolkit/05-hashmap.md), [07 TreeMap](../1-java-toolkit/07-treemap.md)

## Objectives
- **Objective 1: associate keys with values** and look them up.
- **Objective 2: answer nearest-key queries** on an ordered map.
- **Objective 3: rate or limit per key** over time.

```
Map
├── Obj 1: lookup       → hash map, O(1) average
├── Obj 2: nearest key  → ordered map, floor / ceiling
└── Obj 3: per-key state → map key → timestamp or counter
```

| # | Canonical use | Objective |
|---|---|---|
| 1 | Two Sum (1) | 1 |
| 2 | Time Based Key-Value Store (981) | 2 |
| 3 | Logger Rate Limiter (359) | 3 |

## Triggers
- Key → value lookup, counting, grouping → map
- Sorted keys, floor/ceiling on keys → ordered map

## Visual
```
Hash map:    "apple" → 3,  "pear" → 7     (no order)
Ordered map: 10 → "a", 20 → "b", 30 → "c"  (sorted by key)
             floorKey(25) = 20
```

## Representation
- Hash map: hash table (see page 06).
- Ordered map: balanced BST (red-black in Java).
- Key uniqueness is enforced; values can repeat.

## Operations
| Operation | Hash map | Ordered map |
|---|---|---|
| get, put, remove | O(1) avg | O(log n) |
| floor/ceiling on keys | no | O(log n) |
| iteration | arbitrary order | sorted |

## Pitfalls
- Same as set: pick based on whether you need order or range queries.

## Recall
<details><summary>Answer</summary>

Which map gives the value for the largest key ≤ x? An ordered map (floorKey, then get).
</details>
