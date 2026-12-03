# 01 Foundations and estimation
Status: `new`

## Objectives
- **Estimate load before designing**, so the storage, bandwidth and server count follow from numbers.
- **State the non-functional targets** as numbers: availability, latency and durability.
- **Know the rough cost of each operation** so you know when a cache, a shard or another server is worth it.

```
Foundations
├── Obj 1: load estimate   → requests/day, QPS, peak, storage per year
├── Obj 2: targets         → availability %, p99 latency, durability
└── Obj 3: cost of ops     → when a cache, shard or extra server pays off
```

| # | Canonical use | Objective |
|---|---|---|
| 1 | Every design opening (URL shortener, feed, chat) | 1 |
| 2 | Deciding whether one database is enough | 1 |
| 3 | Choosing 99.9% vs 99.99% availability | 2 |

## Triggers
- Users or requests per day given → convert to average QPS (divide by 86,400), then peak is about 2 to 3 times average.
- Words like "highly available", "durable", "fast" → write each as a number.
- About to propose sharding or a cache → check the numbers first.

## Visual
```
1M daily users × 20 requests/day = 20M requests/day
20M ÷ 86,400 s ≈ 230 QPS average
peak ≈ 3× → about 700 QPS
10% writes → about 70 writes/s
70 writes/s × 1 KB × 86,400 s ≈ 6 GB/day
```

## Design template
```
Say out loud, in this order:
1. Users (DAU) and requests per user per day → average QPS, peak 2–3×
2. Read:write ratio
3. Record size × records per day → storage per year
4. Targets: availability, p99 latency, durability
```

## Complexity
| Item | Typical value |
|---|---|
| Cache hit | about 1 ms |
| Same-data-center call | 1–10 ms |
| Database query | 20–50 ms |
| One Postgres instance | a few TB |
| 99.9% availability | about 8.8 hours down per year |

## Pitfalls
- Proposing sharding or caching with no numbers behind it.
- Designing for average load; design for peak.
- Treating 99.9% and 99.99% as close. They allow about 8.8 hours and 53 minutes of downtime per year.

## Recall
How much downtime per year does 99.9% availability allow, and what is the average QPS for 10 million requests per day?

<details><summary>Answer</summary>

About 8.8 hours per year. 10 million ÷ 86,400 is about 116 QPS on average.
</details>

## Sources
System-design-primer (back-of-envelope and latency numbers); Hello Interview core concepts (numbers to know); AlgoMaster 30 concepts.
