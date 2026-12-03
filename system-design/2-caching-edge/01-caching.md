# 01 Caching
Status: `new`

## Objectives
- **Cut read latency** by serving hot data from memory.
- **Protect the database** from repeated reads of the same data.
- **Keep the cache and the source consistent** through invalidation and TTLs.

```
Caching
├── Obj 1: latency       → cache-aside with Redis or Memcached
├── Obj 2: protect db    → TTL plus hit-rate target
└── Obj 3: consistency   → delete on write, TTL as the backstop
```

| # | Canonical use | Objective |
|---|---|---|
| 1 | Design a URL shortener (redirect lookups) | 1 |
| 2 | Design a news feed (timeline reads) | 2 |
| 3 | Design a product page with price updates | 3 |

## Triggers
- Read-heavy, rarely changing data → cache-aside with a TTL.
- Writes must not be lost → write-through, not write-behind.
- Many clients request the same key right after it expires → cache stampede. Use a lock per key or add TTL jitter.
- Cache is down → fall back to the database, and use a circuit breaker so it does not flood.

## Visual
```
read:   app ─► cache ─hit─► value
               │ miss
               ▼
           database ─► cache.set(key, value, TTL) ─► value

write:  app ─► database ─► cache.delete(key)
```

## Design template
```
Pattern: cache-aside
  get(key):    cache.get → on miss: db.read → cache.set(key, v, ttl)
  update(key): db.write → cache.delete(key)
Eviction: LRU, sized for the hit-rate target
Stampede guard: a lock per key, or TTL jitter (±10%)
```

## Complexity
| Operation | Cost |
|---|---|
| Cache get (hit) | O(1) |
| LRU eviction | O(1) with a hash map and a linked list |

## Pitfalls
- Caching data that changes on every request. The hit rate is near zero.
- Updating the cache instead of deleting it. Two concurrent writes can leave an old value behind.
- Same TTL for every key, so a whole group expires together.

## Recall
Why delete the cache key on write instead of setting the new value?

<details><summary>Answer</summary>

Two concurrent writes can finish in the wrong order and leave the older value in the cache. Deleting the key forces the next read to load the latest value from the database.
</details>

## Sources
Hello Interview core concepts (caching, stampedes); AlgoMaster 30 concepts (caching); system-design-primer (cache patterns and trade-offs).
