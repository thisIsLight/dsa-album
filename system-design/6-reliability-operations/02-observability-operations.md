# 02 Observability and operations
Status: `new`

## Objectives
- **See what the system does** with logs, metrics and traces.
- **Alert on user-visible symptoms**, not on every internal number.
- **Deploy and roll back safely** with canaries and feature flags.

```
Observability and operations
├── Obj 1: visibility  → logs, metrics, traces, linked by request id
├── Obj 2: alerting    → latency, error rate, saturation
└── Obj 3: release     → canary, feature flag, automatic rollback
```

| # | Canonical use | Objective |
|---|---|---|
| 1 | Debug a slow request across five services | 1 |
| 2 | Page on-call when checkout fails | 2 |
| 3 | Ship a risky ranking change safely | 3 |

## Triggers
- "How do you find which service is slow?" → distributed trace with a request id.
- "How do you know the system is healthy?" → latency, errors, and saturation on a dashboard.
- A risky change → canary on 1%, then a feature flag, then full rollout.

## Visual
```
request abc:  gateway 12 ms ─► orders 80 ms ─► database 70 ms   (trace)
metrics: p99 latency, error rate, queue depth → dashboard → alert
deploy:  1% canary → compare error rate → 10% → 100%
         rollback automatically if the error rate doubles
```

## Design template
```
Logs: JSON, with request_id and service name; no raw personal data
Metrics: rate, errors, duration (p50, p95, p99) per service
Traces: sample 1% of requests, and keep every error
Alert: p99 above 500 ms for 5 minutes, or error rate above 1%
```

## Complexity
| Item | Cost |
|---|---|
| Metric update | O(1) |
| Trace sampling | storage falls in proportion to the sample rate |

## Pitfalls
- Alerting on CPU instead of user impact.
- Logs with no request id, so cross-service debugging is guesswork.
- Deploying to everyone at once with no rollback plan.

## Recall
Name the three pillars of observability.

<details><summary>Answer</summary>

Logs, metrics and traces.
</details>

## Sources
AlgoMaster 30 concepts (observability, deployment); Grokking building blocks (distributed monitoring, distributed logging); Hello Interview core concepts (operations).
