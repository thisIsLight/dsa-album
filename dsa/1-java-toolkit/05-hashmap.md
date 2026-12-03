# 05 HashMap
Status: `new`

## Objectives
- **Objective 1: O(1) lookup by key**: value, presence, or default.
- **Objective 2: count occurrences** with `merge`.
- **Objective 3: group items by key** with `computeIfAbsent`.
- **Objective 4: remember a derived value per key**: last-seen index, prefix-sum count.

```
HashMap
├── Obj 1: lookup       → get, getOrDefault, containsKey
├── Obj 2: count        → merge(k, 1, Integer::sum)
├── Obj 3: group        → computeIfAbsent(k, x -> new ArrayList<>()).add(v)
└── Obj 4: memo         → map key → index or count, read before writing
```

| # | Canonical use | Objective |
|---|---|---|
| 1 | Two Sum (1) | 1 |
| 2 | Group Anagrams (49) | 3 |
| 3 | Top K Frequent Elements (347) | 2 |
| 4 | Subarray Sum Equals K (560) | 4 |

## Triggers
- Lookup by key, count occurrences, group by key → `HashMap`
- "Have I seen this before?" with values attached → `HashMap`
- Need keys in sorted order → TreeMap (page 07), not HashMap

## Visual
```
Table of buckets (capacity 16 by default, load factor 0.75)

bucket 0:  null
bucket 1:  ("cat", 2) → ("dog", 5)      chaining on collision
bucket 2:  null
...
bucket 15: ("bee", 1)

put(k, v): index = spread(hash(k)) & (capacity - 1)
resize when size > 0.75 * capacity  → capacity doubles, entries rehashed
```

## Java template
```java
Map<String, Integer> map = new HashMap<>();
map.put(key, val);
map.get(key);                          // null if missing
map.getOrDefault(key, 0);
map.containsKey(key);
map.remove(key);
map.merge(key, 1, Integer::sum);       // count: insert 1 or add 1
map.computeIfAbsent(key, k -> new ArrayList<>()).add(v);  // group

// Iterate
for (Map.Entry<String, Integer> e : map.entrySet()) {
    e.getKey(); e.getValue();
}

// Frequency count
for (char ch : s.toCharArray()) map.merge(ch, 1, Integer::sum);
```

## Complexity
| Operation | Average | Worst |
|---|---|---|
| `put`, `get`, `remove`, `containsKey` | O(1) | O(log n) (treeified bucket, Java 8+) |
| iteration | O(capacity + n) | |
| space | O(n) | |

## Pitfalls
- `map.get(k)` returns `null` when missing. Unboxing it into `int` throws NPE. Use `getOrDefault`.
- Keys need correct `equals` **and** `hashCode`. Mutable keys break lookups.
- Iteration order is not guaranteed. Use `LinkedHashMap` for insertion order or `TreeMap` for sorted order.
- Modifying the map while iterating over `entrySet()` throws `ConcurrentModificationException`.
- Internals to know: default capacity 16, load factor 0.75, bucket becomes a tree at 8 entries (and table at least 64).

## Recall

Write a one-line frequency count for the characters of `s`, and say why `getOrDefault` matters.

<details><summary>Answer</summary>

`for (char c : s.toCharArray()) map.merge(c, 1, Integer::sum);`. `get` returns null for a missing key, and unboxing null into `int` throws NPE.
</details>
