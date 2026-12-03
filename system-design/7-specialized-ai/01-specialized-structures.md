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

## Deep dive
<details><summary>In-depth explanation</summary>

Some problems have a specialized structure that is much cheaper than the obvious one. In interviews these come up as "nearby drivers", "have we seen this URL", "how many unique visitors", and "give every new record an ID". Knowing the structure and its error behavior is what earns the points.

### Geospatial: geohash
A geohash encodes a latitude and longitude as a string. The string is built by repeatedly halving the world's longitude and latitude ranges, and each character records the half chosen. Nearby points usually share a prefix, so "nearby" becomes "same prefix".

Precision by string length (approximate cell size):
- 4 characters: about 39 km × 20 km
- 5 characters: about 4.9 km × 4.9 km
- 6 characters: about 1.2 km × 0.6 km
- 7 characters: about 150 m × 150 m

**The edge problem.** Two points a few metres apart can have different prefixes if they sit on a cell boundary. So a nearby search reads the cell plus its eight neighbours. Store drivers in a key-value store keyed by geohash cell, and query nine keys.

### Geospatial: quadtree
A quadtree splits a region into four quadrants, and splits again wherever there are too many points. Dense areas get fine cells, empty areas stay coarse. Good when points are unevenly spread across a city. S2 (Google) and H3 (Uber) are hierarchical cell systems that serve the same role at global scale, with better properties than geohash near the poles and edges.

### Bloom filter
A Bloom filter answers "is this item in the set?" with a fixed amount of memory. It has m bits and k hash functions. Adding an item sets k bits. Checking an item looks at its k bits: if any is zero, the item is definitely absent. If all are one, the item is probably present.

- False positives are possible. False negatives are not.
- The false-positive rate is about (1 − e^(−kn/m))^k for n items.
- For a 1% rate, you need about 9.6 bits per item, and k ≈ 7.

Crawler use: before fetching a URL, check the filter. A "probably seen" answer means skip it. The rare false positive skips a page that was never visited, which is acceptable. Deletion is not supported in a plain Bloom filter.

### HyperLogLog
HyperLogLog counts distinct items with a small, fixed memory footprint, such as 12 KB for billions of items. It hashes each item, and uses the leading zeros of each hash to estimate how many distinct items there are, averaged over many registers. The standard error is about 1.04 divided by the square root of the number of registers, so about 0.8% with 16,384 registers. Use it for unique visitors per day. It cannot give an exact count.

### Count-min sketch
A two-dimensional array of counters with several hash functions. Each increment updates one counter per row. The estimate for an item is the minimum of its counters, so it never underestimates, and it may overestimate. Use it for frequency estimates, such as heavy hitters or top-K trends, in bounded memory.

### Top K
For the top K items in a stream, keep a min-heap of size K holding the current best. For each item with its count, if its count exceeds the heap's minimum, replace the minimum. Combine with a count-min sketch when the counts themselves cannot be stored for every item.

### Unique IDs: Snowflake
A 64-bit ID built from parts, so no coordination is needed for each ID:
- 41 bits of millisecond timestamp (about 69 years from a chosen epoch)
- 10 bits of machine ID (up to 1,024 machines)
- 12 bits of sequence (4,096 IDs per millisecond per machine)

IDs are roughly time-ordered, which helps indexes. The weak point is clock skew. If a machine's clock jumps backwards, it can produce duplicate IDs. Handle it by refusing to generate IDs until the clock catches up, or by waiting out the skew.

### How to say it
"Nearby search uses geohash cells at length 6, querying the cell and its neighbours. Crawl dedup uses a Bloom filter at 1% false positives, about 10 bits per URL. Unique daily visitors use HyperLogLog. IDs are 64-bit Snowflake, so no central sequence."

### Common mistakes
- A Bloom filter where a false positive breaks correctness.
- Exact counts from HyperLogLog.
- A single database sequence for every ID.
</details>
