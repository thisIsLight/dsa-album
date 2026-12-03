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

## Sources
AlgoMaster 30 concepts (circuit breaker, bulkhead, retry); Hello Interview core concepts (failure handling); system-design-primer (availability patterns, failover).
