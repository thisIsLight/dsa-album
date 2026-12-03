# 01 Specialized structures
Status: `new`

## Objectives
- **Index locations** for nearby-search with geohash, quadtree or S2.
- **Estimate at scale** with Bloom filters, HyperLogLog and count-min sketches.
- **Generate unique IDs** across machines without a central bottleneck.

```
Specialized structures
├── Obj 1: location     → geohash cells, quadtree, S2
├── Obj 2: estimates    → Bloom filter, HyperLogLog, count-min sketch
└── Obj 3: unique IDs   → Snowflake-style: time, machine, sequence
```

| # | Canonical use | Objective |
|---|---|---|
| 1 | Design a ride-hailing nearby search (Uber) | 1 |
| 2 | Design a web crawler (seen-URL check) | 2 |
| 3 | Design a URL shortener (ID generation) | 3 |

## Triggers
- "Find drivers within 2 km" → geohash cells or a quadtree.
- "Have we seen this before?" → Bloom filter. False positives are possible; false negatives are not.
- "Count unique users at huge scale" → HyperLogLog, which is approximate.
- "Top K trending" → heap over counts, or a count-min sketch.
- "Unique IDs across many machines" → Snowflake-style IDs.

## Visual
```
geohash 9q8yy5: a 6-character prefix covers about 1.2 km
  search the cell plus its 8 neighbours

Bloom filter: each item sets k bits
  query → "maybe seen" or "definitely not seen"

Snowflake ID (64 bits): [41 bits time][10 bits machine][12 bits sequence]
```

## Design template
```
Nearby search: geohash length 6 plus neighbouring cells
Dedup: Bloom filter, 1% false-positive target, sized from expected items
Unique users: HyperLogLog per day, about 0.8% error
IDs: 64-bit Snowflake, no coordination per ID
```

## Complexity
| Operation | Cost |
|---|---|
| Bloom insert or query | O(k) hash computations |
| HyperLogLog add | O(1), fixed memory |
| Snowflake ID | O(1), no network call |

## Pitfalls
- Using a Bloom filter where a false positive breaks correctness.
- Expecting exact counts from HyperLogLog.
- One database sequence as the ID source for every write.

## Recall
Can a Bloom filter say an item is in the set when it is not?

<details><summary>Answer</summary>

Yes, that is a false positive. It never says an item is absent when it was added.
</details>

## Sources
Grokking building blocks (sequencer, distributed search, sharded counters); AlgoMaster System Design Fundamentals (geospatial, probabilistic data structures); system-design-primer (unique ID generation).
