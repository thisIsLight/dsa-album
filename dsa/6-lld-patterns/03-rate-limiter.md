# 6.3 Rate Limiter
Status: `new`

## Prompt
Allow at most N requests per user per time window. Reject the rest. Discuss token bucket vs sliding window.

## Visual
```
Token bucket (capacity C, refill R tokens/sec)
  tokens: [● ● ● ○ ○]   request takes 1 token; empty → reject
  refill lazily: tokens = min(C, tokens + elapsed × R)

Sliding window log: keep timestamps; drop those older than window; count.
```

## Java template
```java
// Token bucket, per key
class TokenBucket {
    private final long capacity;
    private final double refillPerMs;
    private double tokens;
    private long last;

    TokenBucket(long capacity, double refillPerSec) {
        this.capacity = capacity;
        this.refillPerMs = refillPerSec / 1000.0;
        this.tokens = capacity;
        this.last = System.currentTimeMillis();
    }

    synchronized boolean allow() {
        long now = System.currentTimeMillis();
        tokens = Math.min(capacity, tokens + (now - last) * refillPerMs);
        last = now;
        if (tokens >= 1) { tokens -= 1; return true; }
        return false;
    }
}

// Per-user map
Map<String, TokenBucket> buckets = new ConcurrentHashMap<>();
boolean ok = buckets.computeIfAbsent(userId, u -> new TokenBucket(10, 5)).allow();
```

## Complexity
allow(): O(1). Sliding log: O(requests in window) per call.

## Pitfalls
- Thread safety: `synchronized` per bucket, or atomic operations.
- Use a monotonic clock (`System.nanoTime`) in production; wall clock can jump.
- Memory growth: evict idle users.

## Clarifying questions
- Per user, per IP, or global?
- Burst allowed? Strict window or approximate?
- Distributed or single process?

## Recall
<details><summary>Answer</summary>

Why does a token bucket allow bursts but a fixed-window counter does not guarantee smooth rate? A bucket accumulates up to capacity while idle, so a burst up to capacity is allowed; the refill rate caps the long-term average.
</details>
