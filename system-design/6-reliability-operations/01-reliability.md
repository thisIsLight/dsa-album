# 01 Reliability
Status: `new`

## Objectives
- **Stop one slow dependency from taking everything down** with timeouts, circuit breakers and bulkheads.
- **Retry safely** with backoff and jitter, and only on idempotent calls.
- **Survive zone and region failures** with replication and failover.

```
Reliability
├── Obj 1: isolate      → timeout, circuit breaker, bulkhead
├── Obj 2: retry        → backoff, jitter, idempotent calls only
└── Obj 3: survive      → replicas across zones, failover to another region
```

| # | Canonical use | Objective |
|---|---|---|
| 1 | Design a checkout flow (payment service is slow) | 1 |
| 2 | Design a notification sender (transient errors) | 2 |
| 3 | Design a globally available service (region outage) | 3 |

## Triggers
- A downstream service is slow or failing → circuit breaker.
- Transient errors on idempotent calls → retry with exponential backoff and jitter.
- One noisy tenant or feature → bulkhead: a separate pool or quota.
- The system must survive a region outage → multi-region replicas with failover.

## Visual
```
closed ──5 failures──► open ──wait 30 s──► half-open
   ▲                                          │
   │             one probe succeeds          │
   └──────────────────────────────────────────┘
                 probe fails → back to open
```

## Design template
```
Timeout: 300 ms per call to the payment service
Retry: 3 attempts, backoff 100 ms doubling, ±50% jitter, idempotent calls only
Breaker: open after 50% errors in 10 s; half-open after 30 s
Fallback: cached response or a degraded feature
```

## Complexity
| Item | Cost |
|---|---|
| Circuit breaker check | O(1) |
| Retries | multiply load by the attempt count |

## Pitfalls
- Retries with no timeout or jitter. Clients retry together and overload the recovering service.
- All replicas in one zone. A zone outage takes everything down.
- A breaker with no fallback. It only fails faster.

## Recall
Why add jitter to retries?

<details><summary>Answer</summary>

Without jitter, many clients retry at the same moments and spike the load on a recovering service. Random delays spread the retries out.
</details>

## Deep dive
<details><summary>In-depth explanation</summary>

Reliability is about failing well. Systems fail: servers crash, networks slow, dependencies overload. The question is whether one failing part drags the rest down, and whether recovery happens without a human.

### Timeouts and deadlines
Every remote call needs a timeout. Without one, a stuck dependency holds threads until the caller runs out of them, and the failure spreads upstream. A **deadline** is better than a per-call timeout: the request carries an absolute deadline, and each hop uses only the time remaining. A checkout with a 2-second budget that spends 1.5 seconds in the first service has 0.5 seconds for the rest.

### Retries with backoff and jitter
Retry only transient errors (timeouts, 503) and only idempotent operations. Wait between attempts, growing exponentially:

sleep = random(0, min(cap, base × 2^attempt))

This is **full jitter**. Without the random part, every client that failed at the same moment retries at the same moment, and the recovering service is hit by a spike each time. Add a **retry budget** too: if retries exceed, say, 10% of requests, stop retrying. Otherwise retries multiply load during an outage, which turns a partial failure into a total one.

### Circuit breaker
The breaker wraps calls to a dependency and tracks failures:
- **Closed.** Calls pass through. Failures are counted over a window.
- **Open.** When the failure rate passes a threshold (for example 50% of the last 20 calls), calls fail immediately without touching the dependency, for a cool-down period.
- **Half-open.** After the cool-down, a few probe calls go through. If they succeed, the breaker closes. If they fail, it opens again.

The breaker protects both sides: the caller stops waiting, and the dependency gets time to recover.

### Bulkhead
A bulkhead isolates resources so one part cannot use all of them. Separate thread pools or connection pools per dependency. A slow recommendation service then exhausts only its own pool, and checkout keeps working. Per-tenant quotas do the same for noisy customers.

### Load shedding and degradation
When the system is over capacity, refusing some requests is better than slowing all of them. Shed low-priority work first (analytics, prefetch). Degrade features: show cached recommendations, skip the optional widget, or accept the order and confirm the payment later. Plan the fallback before you need it.

### Health checks
- **Liveness** asks "is the process alive?" Restart it if not.
- **Readiness** asks "can it take traffic now?" Remove it from the load balancer if not.
Confusing the two causes restart loops: a process that is alive but waiting on a database gets restarted repeatedly instead of being taken out of rotation.

### Zones and regions
- **Multi-zone.** Replicas in separate data centers within one region. Protects against a single facility failure, with low latency between zones.
- **Multi-region.** Replicas in distant regions. Protects against a whole region failing, at the cost of replication latency and harder consistency.
- **Active-passive.** A standby takes over on failure. Failover takes time.
- **Active-active.** Every region serves traffic. Faster recovery, but writes need conflict handling.

Two targets define the design: **RTO** (recovery time objective: how long you can be down) and **RPO** (recovery point objective: how much data you can lose). Active-active with asynchronous replication gives a small RTO and a non-zero RPO.

### SLOs and error budgets
An SLO sets a target, such as 99.9% of requests succeed within 300 ms. The error budget is the allowed failure (0.1%). While budget remains, the team can ship risky changes. When it is spent, the team focuses on reliability. This turns a debate about risk into a number.

### How to say it
"The payment call has a 300 ms deadline, with three retries using full jitter, and only for idempotent requests with a key. A breaker opens at 50% failures, and checkout falls back to a queued payment, so users still place orders during a payment outage."

### Common mistakes
- Retries with no timeout, no jitter, and no budget.
- All replicas in one zone.
- A breaker with no fallback. It only fails faster.
</details>
