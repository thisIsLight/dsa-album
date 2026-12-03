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

## Deep dive
<details><summary>In-depth explanation</summary>

A cache keeps a copy of data in a faster store, so most reads never reach the database. The benefit depends on the hit rate, the mechanism that keeps the copy correct, and what happens when the cache is empty or down.

### Hit rate and average latency
If a cache hit costs `Tc` and a miss costs `Tc + Td` (the cache check plus the database read), the average read is:

average = h × Tc + (1 − h) × (Tc + Td)

With a 1 ms cache, a 30 ms database and a 90% hit rate, the average is about 4 ms. At 50% it is about 16 ms. The hit rate matters far more than the cache speed, so design the key space and the TTL around it.

### The patterns
- **Cache-aside (lazy loading).** The application checks the cache, reads the database on a miss, and fills the cache. It is the default. The cache holds only what is actually read.
- **Read-through.** The cache itself loads from the database on a miss. Same effect as cache-aside, but the logic lives in the cache layer.
- **Write-through.** A write goes to the cache and the database together, before the request returns. Reads stay fresh, and writes are slower.
- **Write-behind (write-back).** A write goes to the cache, and the database is updated later in batches. Writes are fast, but a crash before the flush loses data.
- **Refresh-ahead.** The cache reloads entries before they expire, based on predicted access. It wastes work when predictions are wrong.

### Eviction
When the cache is full, something must go:
- **LRU** (least recently used) is the common default.
- **LFU** (least frequently used) keeps popular items better, but adapts slowly when popularity shifts.
- **TTL** (time to live) expires entries by age regardless of size. Use it for data that goes stale.

### Stale data and the race
The race that bites in interviews: request A misses, reads the old value from the database. Request B writes the new value and deletes the cache key. Request A then writes the old value into the cache. The cache now holds stale data until the TTL expires. Deleting on write, rather than setting, shrinks the window. A short TTL bounds the damage.

### Cache stampede
When a hot key expires, many requests miss at once, and all of them hit the database. Options:
- **Lock per key.** The first miss takes a lock and loads the value. Others wait or get the stale value.
- **Stale-while-revalidate.** Serve the expired value once while one request refreshes it.
- **Early probabilistic refresh.** Each request may refresh a little before expiry, so one request refreshes it early.
- **TTL jitter.** Add ±10% random variation to TTLs, so related keys do not expire together.

### Other failure modes
- **Cache penetration.** Requests for keys that do not exist always miss and always hit the database. Cache the negative result for a short time, or check a Bloom filter first.
- **Hot keys.** One key gets most of the traffic and overloads one cache node. Replicate it under several keys, such as `key#1` to `key#5`, and read a random copy.
- **Cache outage.** When the cache is down, every request goes to the database. Use a circuit breaker, and keep the database sized to survive a partial cache loss.

### Redis or Memcached
Memcached is a simple, multi-threaded cache for plain key-value data. Redis adds data structures (lists, sets, sorted sets), persistence, replication, and atomic scripts. For interviews, Redis is the usual answer, because rate limiting, counters and leaderboards need its structures.

### How to say it
"Cache-aside with a 5-minute TTL. On write I delete the key rather than update it, to avoid a stale refill race. Hot keys get a jittered TTL to prevent stampedes, and missing keys are cached as empty for 30 seconds."

### Common mistakes
- Caching data that changes on every request.
- Updating instead of deleting on write.
- One TTL for every key.
</details>
