# 06 Hash Table
Status: `new`
Java tool: see [05 HashMap](../1-java-toolkit/05-hashmap.md), [06 HashSet](../1-java-toolkit/06-hashset.md)

## Objectives
- **Objective 1: find a value by key** in O(1) on average.
- **Objective 2: count and group** by key.
- **Objective 3: check presence fast** to avoid repeated work.

```
Hash table
├── Obj 1: key → value    → hash, bucket, compare with equals
├── Obj 2: count / group  → merge, computeIfAbsent
└── Obj 3: presence       → contains check before a costly step
```

| # | Canonical use | Objective |
|---|---|---|
| 1 | Two Sum (1) | 1 |
| 2 | Group Anagrams (49) | 2 |
| 3 | Contains Duplicate (217) | 3 |

## Triggers
- O(1) average lookup by key → hash table
- Counting, deduplication, "seen before" → hash table
- Need order → not a plain hash table (TreeMap, LinkedHashMap)

## Visual
```
key "cat" → hash → 0x2A → index = hash & (capacity-1) = 2

buckets:  [0] null
          [1] null
          [2] ("cat",1) → ("dog",4)     collision → chain
          [3] ("bee",9)
```

## Representation
- Array of buckets; each bucket holds a linked chain (or tree when long).
- Java HashMap: `hash = h ^ (h >>> 16)` spreads high bits; index = `hash & (n-1)` (n is a power of two).
- Default capacity 16, load factor 0.75: resize (double) when size > 0.75 × capacity; entries are rehashed.
- Bucket becomes a red-black tree at 8 entries (table ≥ 64), so worst-case lookup is O(log n).

## Operations
| Operation | Average | Worst |
|---|---|---|
| put, get, remove | O(1) | O(n) chaining; O(log n) with Java treeification |
| resize | O(n) amortized | |

## Pitfalls
- Poor `hashCode` causes many collisions and degrades to O(n).
- Mutable keys change their hash after insertion, so lookups fail.
- Load factor controls the time–space trade-off.

## Recall
<details><summary>Answer</summary>

Why is the bucket index computed with `hash & (n-1)` rather than `%`? When n is a power of two, `& (n-1)` is equivalent to modulo and faster.
</details>
