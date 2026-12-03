# 01 Messaging and queues
Status: `new`

## Objectives
- **Decouple producers and consumers** with a queue.
- **Fan one event out to many consumers** with pub/sub or a log.
- **Handle failures** with retries, dead-letter queues and backpressure.

```
Messaging
├── Obj 1: decouple     → queue: each message handled once
├── Obj 2: fan-out      → pub/sub: each subscriber gets a copy; log: replayable
└── Obj 3: failures     → retry with backoff, dead-letter queue, bounded length
```

| # | Canonical use | Objective |
|---|---|---|
| 1 | Design an image processing pipeline (queue) | 1 |
| 2 | Design a notification system (fan-out) | 2 |
| 3 | Design a messaging app's delivery path (retries) | 3 |

## Triggers
- Work can happen later, such as sending email or resizing images → queue.
- Many independent consumers need one event → pub/sub or a log such as Kafka.
- Replay, or order within a key → partitioned log.
- Traffic bursts → queue absorbs the spike while consumers scale.

## Visual
```
queue:    producer ─► [ m m m ] ─► worker 1 or worker 2   (each message once)
pub/sub:  publisher ─► topic ─► subscriber A, B, C         (each gets a copy)
log:      partition 0: 0 1 2 3 4 ...   consumer group keeps its own offset
```

## Design template
```
Queue: at-least-once delivery; visibility timeout 30 s
Consumer: idempotent handler, deduplicated by message id
Failure: retry 3 times with backoff, then dead-letter queue
Backpressure: bounded queue; producer is told to slow down when it is full
```

## Complexity
| Operation | Cost |
|---|---|
| Enqueue or dequeue | O(1) typical |
| Ordering | guaranteed only within one partition |

## Pitfalls
- Assuming exactly-once delivery. Design the consumer for duplicates.
- Expecting order across partitions.
- Unbounded queues hide overload until memory runs out.

## Recall
What is a dead-letter queue for?

<details><summary>Answer</summary>

It holds messages that failed too many times, so they stop blocking the main queue. They can be inspected and replayed later.
</details>

## Sources
Hello Interview core concepts (messaging); AlgoMaster 30 concepts (message queues, delivery, dead-letter queues); Grokking building blocks (messaging queue, pub-sub).
