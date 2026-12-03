# 02 Networking and API
Status: `new`

## Objectives
- **Choose the transport**: HTTP over TCP for requests; UDP only where latency matters more than reliability.
- **Define the API contract** with a few endpoints, methods, and pagination that does not skip items.
- **Choose how the server pushes updates** to clients: polling, Server-Sent Events, WebSockets, or webhooks.

```
Networking and API
├── Obj 1: transport      → HTTP over TCP; UDP only for real-time media
├── Obj 2: contract       → REST resources, cursor pagination, idempotency key
└── Obj 3: server push    → SSE (one-way), WebSocket (two-way), webhook (server to server)
```

| # | Canonical use | Objective |
|---|---|---|
| 1 | Design a URL shortener (create and redirect) | 2 |
| 2 | Design a payment API (retries on writes) | 2 |
| 3 | Design a live score or chat feed | 3 |

## Triggers
- "Real-time updates" → name the push method: SSE for server-to-client, WebSocket for two-way, long polling as the fallback.
- A write can be retried → add an idempotency key.
- Internal high-volume service calls → gRPC. Public API → REST.
- Many clients need different fields → GraphQL, but note that caching gets harder.

## Visual
```
client ──DNS──► IP address
  │  HTTPS (TLS over TCP)
  ▼
[load balancer] ─► [app server] ─► [database]
  │
  └── push: SSE or WebSocket, connection kept open
```

## Design template
```
Endpoints (4–5 is enough):
POST /orders              body: items        → 201 {order_id}   Idempotency-Key header
GET  /orders/{id}         → 200 order
GET  /orders?cursor=...   → page + next_cursor (cursor, not offset)
Push: SSE /orders/{id}/events   (server to client only)
```

## Complexity
| Item | Cost |
|---|---|
| TCP connection | one round trip before data |
| TLS 1.3 on top | one more round trip |
| Retry without idempotency | risk of a duplicate write |

## Pitfalls
- Proposing WebSockets for any use of "real-time". Feeds often need only server push.
- Offset pagination on a list that changes skips or repeats items. Use a cursor.
- Retrying a payment without an idempotency key.

## Recall
Why does a payment POST need an idempotency key?

<details><summary>Answer</summary>

If the response is lost, the client retries. The key lets the server recognize the repeat and return the original result, so the customer is charged once.
</details>

## Sources
Hello Interview core concepts (networking, API design); AlgoMaster 30 concepts (HTTP, REST, WebSockets, webhooks, idempotency); system-design-primer (communication).
