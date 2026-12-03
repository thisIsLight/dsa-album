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

## Deep dive
<details><summary>In-depth explanation</summary>

Traffic management answers three questions: where does each request go, how much of it do we accept, and who checks it first. The pieces are load balancers, rate limiters, and gateways.

### Load balancers
A load balancer sits in front of a pool of identical servers and spreads requests across them.

**Layer 4 versus Layer 7.** A Layer 4 balancer routes by connection, using IP and port, and does not read the request. It is fast and cheap. A Layer 7 balancer reads the HTTP request, so it can route by path, host name, or header, and terminate TLS. It costs more CPU per request.

**Algorithms:**
- **Round robin.** Each server in turn. Simple, and fine when requests cost about the same.
- **Weighted round robin.** Bigger servers get more requests.
- **Least connections.** The server with the fewest open connections gets the next request. Better when requests vary in length.
- **Power of two choices.** Pick two servers at random, send to the less loaded one. Close to least connections, with much less coordination.
- **Consistent hashing.** Route by key, so the same key always lands on the same server. Used when servers hold caches.

**Health checks.** The balancer probes each server, for example an HTTP endpoint every 5 seconds, and removes servers that fail. A passive check watches real traffic for errors instead.

**Stateless servers.** Horizontal scaling works only if any server can handle any request. Session data goes into a shared store such as Redis, not the server's memory. Otherwise a load balancer sends the next request to a server that does not know the user.

### Rate limiting
A rate limiter decides whether to accept a request now. Four algorithms come up often:
- **Fixed window.** Count requests per minute. Simple, but a client can send the full limit at the end of one window and again at the start of the next, which is double the limit in a short span.
- **Sliding window log.** Store a timestamp for every request in the last window. Exact, but memory grows with the request rate.
- **Sliding window counter.** Keep counts for the current and previous windows, and weight the previous one by how much of it still overlaps. An approximation with small memory.
- **Token bucket.** Tokens refill at a steady rate, up to a capacity. Each request takes one token. It allows short bursts up to the capacity, then holds the average rate. This is the most common choice.
- **Leaky bucket.** Requests queue and leave at a fixed rate. It smooths traffic rather than limiting bursts.

**Distributed limits.** If five servers each allow 100 requests per minute, a client can get 500. Keep the counter in a shared store. A Redis `INCR` with an expiry works for a fixed window. For a token bucket, run the refill and take logic in one Lua script, so two requests cannot both take the last token.

**Response.** Return HTTP 429 with a `Retry-After` header, so well-behaved clients back off.

### API gateway
A gateway is the single entry point for many services. It handles authentication, routing, rate limits, and request logging, so each service does not repeat that work. It can also become a bottleneck or a single point of failure, so run several instances behind a load balancer.

### Scaling up or out
- **Vertical scaling** adds CPU, memory or disk to one machine. Simple, with no code change, but it has a hard ceiling and one failure point.
- **Horizontal scaling** adds machines. No hard ceiling, but it requires stateless servers and a balancer.

### How to say it
"Requests go through a gateway that checks the token and applies a per-user token bucket in Redis, so the limit holds across all gateway instances. Behind it, a Layer 7 balancer routes by path to stateless service instances."

### Common mistakes
- Per-server rate limits.
- Sessions held in memory on one server.
- Forgetting that the gateway itself needs redundancy.
</details>
