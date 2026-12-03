# 03 Traffic management
Status: `new`

## Objectives
- **Spread requests across servers** with a load balancer and health checks.
- **Cap excessive or abusive traffic** with rate limiting.
- **Centralize shared edge concerns** such as authentication and routing in an API gateway.

```
Traffic management
├── Obj 1: spread load    → load balancer, round robin or least connections
├── Obj 2: cap traffic    → rate limiter (token bucket, sliding window)
└── Obj 3: shared entry   → API gateway: auth, routing, rate limits
```

| # | Canonical use | Objective |
|---|---|---|
| 1 | Scale a stateless web tier (any design) | 1 |
| 2 | Design a rate limiter | 2 |
| 3 | Route many microservices behind one entry point | 3 |

## Triggers
- More traffic than one server → scale horizontally, and keep servers stateless (sessions in a shared store).
- A single machine is maxed but the design is simple → scale vertically first.
- Public or abusable endpoints (login, search, send message) → rate limit per user or per IP.
- Many services need the same auth and routing → API gateway.

## Visual
```
clients
  │
[API gateway: auth, routing, rate limit]
  │
[load balancer: round robin, health checks]
  │         │         │
[app 1]   [app 2]   [app 3]    stateless: sessions in Redis
```

## Design template
```
Load balancer: L4 (by connection, fast) or L7 (by path or header)
Algorithm: round robin; least connections for long requests
Rate limit: token bucket per user, 100 requests/min, burst 20
Counter store: Redis, shared by every server
Gateway: verify token, rate limit, route /orders → orders service
```

## Complexity
| Item | Cost |
|---|---|
| Token bucket check | O(1) per request |
| Sliding window log | O(stored requests) per client |
| Vertical scaling | one machine, hard ceiling |
| Horizontal scaling | no practical ceiling, needs stateless design |

## Pitfalls
- Keeping sessions in one server's memory. The load balancer then breaks logins.
- Per-server rate limits: five servers each allowing 100 per minute let 500 through. Use a shared counter.
- A single gateway instance is a single point of failure. Run several.

## Recall
Why do per-server rate limits fail?

<details><summary>Answer</summary>

Each server counts only its own requests, so the real limit is multiplied by the number of servers. A shared counter, such as one in Redis, enforces the limit across all of them.
</details>

## Sources
Hello Interview core concepts (API and rate limiting); AlgoMaster 30 concepts (load balancers, rate limiting, API gateway); system-design-primer (load balancer, reverse proxy).
