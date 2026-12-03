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

## Deep dive
<details><summary>In-depth explanation</summary>

Observability is the ability to answer new questions about a running system without shipping new code. Operations is what you do with those answers: alert, roll out changes safely, and recover. Interviewers ask about both when a design has many services.

### Logs
Write structured logs, usually JSON, with consistent fields: timestamp, service, level, request ID, user ID (hashed or pseudonymous), and the event. Structured logs can be searched by field. Free text cannot. Never log secrets or raw personal data. Log volume costs money, so sample verbose debug logs and keep errors at full volume.

### Metrics
Metrics are numbers over time. Three types cover almost everything:
- **Counter.** Only goes up: requests served, errors. Use rate() to turn it into requests per second.
- **Gauge.** Goes up and down: queue depth, memory in use.
- **Histogram.** Counts values in buckets, so you can compute percentiles: p50, p95, p99. Averages hide the slow tail. A p99 of 800 ms with an average of 90 ms means 1 in 100 requests is very slow.

Two standard sets of metrics:
- **RED** for request-driven services: Rate, Errors, Duration.
- **USE** for resources such as machines and queues: Utilization, Saturation, Errors.

### Distributed tracing
A trace follows one request across services. Each service records a span (name, start, duration, parent) and passes the trace ID to the next call, usually through the W3C `traceparent` header. The trace shows where the time went: gateway 12 ms, orders 80 ms, database 70 ms. Without a trace ID carried across calls, you have logs from each service and no way to connect them.

**Sampling.** Tracing every request is expensive. Head-based sampling decides at the start (keep 1%). Tail-based sampling decides at the end, so it can keep every slow or failed trace. A common setup is 1% of normal requests plus all errors.

### Alerting on symptoms
Alert on what users feel: error rate, latency at p99, availability. Causes such as CPU are for dashboards and investigation. An alert that fires on CPU at 80% pages someone at 3 a.m. for a system that is serving fine.

**Burn-rate alerts.** Tie alerts to the SLO error budget. Alert when the budget is burning fast: for example, if the error budget for the month would be gone within 2 hours at the current rate, page now. If it would last a week, open a ticket. This avoids both missed incidents and alert fatigue.

### Deploying safely
- **Canary.** Send 1% of traffic to the new version. Compare its error rate and latency with the old version. Promote in steps: 1%, 10%, 50%, 100%.
- **Blue-green.** Run the old and new versions side by side, and switch traffic at once. Fast rollback, but double the capacity during the switch.
- **Feature flags.** Ship the code dark, and enable the feature for a percentage of users or a group. Turning a flag off is faster than a redeploy.
- **Automatic rollback.** If the canary's error rate doubles, the pipeline reverts without a human.

Schema migrations need care: deploy code that works with both the old and new schema, migrate data, then remove the old path.

### Runbooks
Each alert links to a runbook: what the alert means, how to check it, how to mitigate it (roll back, disable a flag, scale out), and who to escalate to. A runbook turns a 3 a.m. page into a checklist.

### How to say it
"Each service emits RED metrics and structured logs with the request ID, and traces go through OpenTelemetry with 1% sampling plus all errors. Alerts fire on p99 latency and error rate tied to the SLO burn rate. New versions roll out through a 1% canary with automatic rollback."

### Common mistakes
- Alerting on CPU instead of user impact.
- Averages in place of percentiles.
- Logs with no request ID.
</details>
