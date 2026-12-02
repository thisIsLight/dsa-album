# 17 Composite structures: LinkedHashMap and HashMap + doubly linked list
Status: `new`
Java tool: `LinkedHashMap` (see Section 1, [05 HashMap](../1-java-toolkit/05-hashmap.md))

## Objectives
- **Objective 1: O(1) get and put** with a recency order.
- **Objective 2: evict by policy** when full: least recent or least frequent.
- **Objective 3: keep insertion order** while looking up by key.

```
Composite (map + order)
├── Obj 1: recency      → HashMap + doubly linked list, move to front
├── Obj 2: eviction     → remove tail (LRU) or min-frequency bucket (LFU)
└── Obj 3: order        → LinkedHashMap, access order = true
```

| # | Canonical use | Objective |
|---|---|---|
| 1 | LRU Cache (146) | 1, 2 |
| 2 | LFU Cache (460) | 2 |
| 3 | All O'one Data Structure (432) | 1, 2 |

## Triggers
- Lookup in O(1) and keep an order by recency or insertion → composite
- LRU cache, "most recently used" eviction → HashMap + doubly linked list
- Insertion-ordered iteration → `LinkedHashMap`

## Visual
```
LRU with capacity 3:

HashMap:  key → node                  Doubly linked list (MRU at head)
  1 → node1                           head ⇄ [3] ⇄ [1] ⇄ [2] ⇄ tail
  2 → node2                                   most     least
  3 → node3                                   recent   recent (evict here)

get(1): O(1) lookup, move node1 to head
put(4): full → remove tail node (2), add 4 at head
```

## Java template
```java
// Simplest: LinkedHashMap with access order
class LRU<K, V> extends LinkedHashMap<K, V> {
    private final int cap;
    LRU(int cap) { super(cap, 0.75f, true); this.cap = cap; }   // true = access order
    @Override protected boolean removeEldestEntry(Map.Entry<K, V> e) {
        return size() > cap;
    }
}
```
The manual version (HashMap + doubly linked list with sentinel head and tail) appears in [Real-world problems: LRU cache](../6-lld-patterns/01-lru-cache.md).

## Operations
| Operation | Time |
|---|---|
| get, put, evict | O(1) |
| space | O(capacity) |

## Pitfalls
- `LinkedHashMap` access order must be enabled in the constructor (third argument true).
- `get` also counts as access in access-order mode; it moves the entry.
- Manual version: forgetting to remove the key from the HashMap on eviction.

## Recall
<details><summary>Answer</summary>

Why does LRU need both a HashMap and a doubly linked list? The HashMap gives O(1) lookup; the doubly linked list gives O(1) move-to-front and O(1) eviction of the tail.
</details>
