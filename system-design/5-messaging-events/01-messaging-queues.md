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

## Deep dive
<details><summary>In-depth explanation</summary>

Messaging lets one service hand work or news to another without waiting for it. Three styles come up in designs, and interviewers often ask which one you picked and what happens when things fail.

### Three models
- **Queue (work queue).** A message is delivered to one consumer, which processes it and acknowledges it. Good for background jobs such as sending email or resizing images. Amazon SQS works this way.
- **Pub/sub.** A published message reaches every subscriber to the topic, and each gets its own copy. Good for fan-out: one "order placed" event goes to billing, shipping and analytics.
- **Log.** Messages are appended to partitions and kept for a retention period. Consumers track their own offsets, so they can replay history or start from any point. Kafka works this way. A consumer group shares partitions among its members, so each partition is read by one member at a time.

### Acknowledgement and visibility
In a queue, a consumer receives a message and it becomes invisible for a visibility timeout (say 30 seconds). If the consumer acknowledges it, the message is deleted. If not, it becomes visible again and another consumer gets it. This is why processing can happen twice: a consumer can finish the work, crash before acknowledging, and the message is redelivered.

### Delivery guarantees
- **At most once.** Acknowledge before processing. A crash loses the message.
- **At least once.** Acknowledge after processing. A crash causes a duplicate. This is the usual default.
- **Exactly once.** Achievable inside a system, with idempotent producers and transactional reads and writes (Kafka supports this). Across an external side effect, such as a payment call, it is still only achieved by idempotency keys on that call.

The practical rule: design the consumer to tolerate duplicates. Store the message ID with the result, and skip messages already seen.

### Ordering
Kafka orders messages within a partition only. Choose the partition key to match the ordering need: all events for one order use the order ID as the key, so they stay in order. Ordering across partitions is not guaranteed. A queue like SQS offers ordering only in its FIFO variant, with lower throughput.

### Dead-letter queues
A message that fails processing a set number of times (say 3, with backoff) moves to a dead-letter queue. The main queue keeps flowing, and an engineer can inspect the messages, fix the bug, and replay them. Without this, one bad message blocks a queue or loops forever (a poison message).

### Backpressure
If producers are faster than consumers, the queue grows until memory or storage runs out. Options:
- Bound the queue length, and make producers wait or fail when it is full.
- Scale consumers up when consumer lag (messages behind) rises.
- Shed low-priority work first.

Consumer lag is the key metric: how far behind the newest message each consumer is.

### How to say it
"Image resizing goes through an SQS queue, with 3 retries and a dead-letter queue. The order events go to a Kafka topic partitioned by order ID, so billing, shipping and analytics each read their own copy, in order per order. Handlers are idempotent."

### Common mistakes
- Assuming exactly-once delivery without saying how.
- Expecting order across partitions.
- Unbounded queues.
</details>
