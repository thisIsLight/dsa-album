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

## Deep dive
<details><summary>In-depth explanation</summary>

Networking decides how a request travels, and the API decides what it asks for. Interviewers usually care about three things: which transport you chose and why, how a retried write stays safe, and how the server pushes data back.

### What happens on one request
1. **DNS lookup.** The client resolves the host name to an IP address. Answers are cached by resolvers and by the operating system, for the TTL the authoritative server gives.
2. **TCP handshake.** One round trip to open a reliable connection.
3. **TLS handshake.** With TLS 1.3, one more round trip before encrypted data flows. Connection reuse (keep-alive) avoids paying these costs on every request.
4. **HTTP request and response.** HTTP/1.1 sends one request at a time per connection. HTTP/2 multiplexes many requests over one connection. HTTP/3 runs over QUIC, which uses UDP underneath, and avoids head-of-line blocking across streams.

### Choosing TCP or UDP
TCP retransmits lost packets and keeps order, which suits files, payments and API calls. UDP sends without those guarantees, which suits live audio, video calls and games, where a late packet is worse than a missing one. In most interview designs, the answer is HTTP over TCP, and UDP appears only for real-time media.

### REST and idempotency
In REST, the HTTP method states the intent:
- GET reads, and is safe and idempotent.
- PUT replaces a resource, and is idempotent: sending it twice leaves the same state.
- DELETE removes, and is idempotent in effect.
- POST creates or triggers an action, and is not idempotent by default.

A retried POST can create two orders or charge twice. The fix is an **idempotency key**. The client sends a unique key, such as a UUID, with the request. The server stores the key with the response for some time, for example 24 hours. A repeat with the same key returns the stored response without running the action again. The check and the write must be atomic, or two concurrent retries can both pass the check.

### Pagination
- **Offset pagination** (`?page=5&size=20`) is simple, but the database must skip rows, so deep pages are slow. Inserts shift the list, so items get skipped or repeated between pages.
- **Cursor pagination** (`?after=<last_seen_key>`) asks for the rows after a known position. It is fast on an index and stable under inserts. Use it for feeds and any list that changes.

### Server push
- **Polling.** The client asks every few seconds. Simple, but wastes requests.
- **Long polling.** The server holds the request until an event happens or a timeout passes, then the client asks again. Works everywhere.
- **Server-Sent Events (SSE).** A single long-lived HTTP response that the server writes to. One-way, server to client. The browser reconnects automatically and can resume from the last event ID.
- **WebSockets.** Upgraded from HTTP, then a two-way connection. Use it when the client also sends frequent messages, such as chat or collaborative editing. Each connection is stateful, so the system must route messages to the server holding the connection, often through a pub/sub layer.
- **Webhooks.** The server calls the client's URL when an event happens. The receiver must verify a signature, deduplicate by event ID, and return a 2xx response quickly. The sender retries failures with backoff.

### How to say it
"I'll use REST over HTTPS. Order creation takes an idempotency key, so a retried request returns the same order. Order status updates go over SSE, since the client only receives them. If the client also needed to send frequent messages, I'd use WebSockets."

### Common mistakes
- Proposing WebSockets for any "real-time" phrase.
- Offset pagination on a feed.
- Retrying a non-idempotent POST with no key.
</details>
