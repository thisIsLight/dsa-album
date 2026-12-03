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

## Deep dive
<details><summary>In-depth explanation</summary>

Estimation is the first thing an interviewer checks, because every later decision depends on it. The goal is not exact numbers. The goal is to be within a factor of two or three, and to show which number drives which decision.

### The chain of estimates
Start from users and move outward:
1. **Daily active users (DAU).** Use the number the prompt gives, or assume one. Say the assumption out loud.
2. **Requests per user per day.** For example, 20 for a feed, 2 for a checkout flow.
3. **Average QPS.** Requests per day divided by 86,400 seconds. For 20 million requests, that is about 230 per second.
4. **Peak QPS.** Use two to three times the average. Design for the peak, not the average.
5. **Read to write ratio.** A feed is often 100:1. A logging system is often 1:100. This ratio picks the caching and replication strategy.
6. **Storage.** Record size times records per day, times 365 for a year, times the replication factor (usually 3).
7. **Bandwidth.** QPS times average response size. For 230 QPS and 50 KB responses, that is about 11.5 MB per second.

### Powers of two
You will need these when sizing memory, IDs, or addresses:
- 2^10 is about 1 thousand (1 KB)
- 2^20 is about 1 million (1 MB)
- 2^30 is about 1 billion (1 GB)
- 2^32 is about 4 billion, so a 32-bit ID space is too small for a global system
- 2^64 is far beyond any realistic count

### Availability in numbers
Availability is the fraction of time the system answers correctly. Each extra nine cuts the downtime budget by ten:
- 99% allows about 3.65 days of downtime per year
- 99.9% allows about 8.8 hours
- 99.99% allows about 53 minutes
- 99.999% allows about 5 minutes

Components in series multiply: two services at 99.9% each, both needed, give about 99.8%. Components in parallel, where either one is enough, raise availability: two independent 99.9% replicas give about 99.9999%, if failures are truly independent. Failures are rarely fully independent, which is why replicas go in different zones.

### Latency numbers to remember
The exact values change with hardware, so use them as orders of magnitude:
- Main memory read: about 100 nanoseconds
- SSD random read: about 100 microseconds
- Round trip inside one data center: about 0.5 to 1 millisecond
- Disk seek on spinning media: about 10 milliseconds
- Round trip across continents: about 100 to 150 milliseconds

The practical lesson: a network hop costs far more than a memory read, and a cross-region call costs far more than a local one. This is why caches sit close to the application, and why global systems put data close to users.

### Latency versus throughput
Latency is how long one request takes. Throughput is how many requests finish per second. Adding servers raises throughput. It does not lower the latency of a single request. A design can have high throughput and poor latency, and interviewers ask about both.

### How to say it
Write the numbers in a corner of the board, then say: "At 230 average QPS and a peak of about 700, one database can handle the reads, so I will not shard yet. The writes are 70 per second, which is also small." Then name the decision that follows from the numbers.

### Common mistakes
- Estimating only the average, then sizing the system for it.
- Forgetting the replication factor when estimating storage.
- Using decimal and binary units interchangeably without noticing. The error is small at this level, so it is fine to round.
</details>
