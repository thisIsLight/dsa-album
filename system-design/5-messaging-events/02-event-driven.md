# 02 Event-driven systems
Status: `new`

## Objectives
- **Model changes as events** so other services react without direct calls.
- **Separate writes from reads** with CQRS when their shapes differ.
- **Aggregate events over time** with windows in stream processing.

```
Event-driven
├── Obj 1: events       → publish a fact; subscribers react
├── Obj 2: read models  → CQRS: projections built from events
└── Obj 3: streams     → windows for counts and trends
```

| # | Canonical use | Objective |
|---|---|---|
| 1 | Design an order system that notifies other services | 1 |
| 2 | Design a leaderboard or feed (read-optimized view) | 2 |
| 3 | Design real-time trending topics | 3 |

## Triggers
- "Notify other systems when X changes" → publish an event instead of calling each system.
- Read shape is very different from the write shape → CQRS with a projection.
- History or audit must be reconstructable → event sourcing.
- Live counts or trends → stream processing with time windows.

## Visual
```
write API ─► event log ─► projector ─► read model (feed table)
                  └────► stream job ─► 1-minute window counts
```

## Design template
```
Event: OrderPlaced { order_id, user_id, at }
Projection: feed_by_user updated per event; eventually consistent
Window: tumbling 1 minute; late events accepted for 5 minutes
```

## Complexity
| Item | Cost |
|---|---|
| Projection update | O(1) per event |
| Window count | O(1) per event per window |

## Pitfalls
- Reading the read model right after a write and seeing old data. Say the read is eventually consistent.
- Changing event shapes without versioning. Consumers break silently.
- Event sourcing everywhere, when plain CRUD is enough.

## Recall
What is CQRS?

<details><summary>Answer</summary>

Commands (writes) and queries (reads) use different models. Writes update the source of truth, and projections build read-optimized views from the events.
</details>

## Deep dive
<details><summary>In-depth explanation</summary>

An event-driven design records what happened as events, and lets other parts of the system react. The pattern has three layers: events as facts, read models built from them (CQRS), and stream processing that turns them into live numbers.

### Events as facts
An event describes something that already happened: `OrderPlaced`, `PaymentFailed`. It is named in the past tense and carries the data consumers need. Three kinds appear in practice:
- **Notification.** "Something changed; go look." Small events, and the consumer calls back for details.
- **State transfer.** The event carries the new state. Consumers do not need to call back, but events are larger.
- **Event sourcing.** The events are the source of truth, not a side channel.

Use notification or state-transfer events for integration between services. Event sourcing is a heavier choice for systems where history itself matters.

### Event sourcing
Instead of storing the current balance, store every deposit and withdrawal in an append-only log. The current state is the result of replaying the log. Benefits: a full audit trail, and the ability to rebuild any view later. Costs: queries on current state need a projection, replay gets slow, so take **snapshots** every N events, and schema changes to old events need careful versioning.

### CQRS
Command Query Responsibility Segregation separates the write model (commands that change state) from the read model (queries). Writes update the source of truth. Projections consume events and maintain read-optimized tables, such as a feed table keyed by user, or a leaderboard in a sorted set. Reads are then simple and fast.

The trade-off is eventual consistency: a user who writes and immediately reads may see the projection behind. Show the write in the UI optimistically, or read from the write model for the user's own changes.

### Stream processing
Stream processors compute over events as they arrive. The key concept is the **window**:
- **Tumbling.** Fixed, non-overlapping windows, such as one minute. Each event belongs to one window.
- **Sliding (hopping).** Overlapping windows, such as a 5-minute window every minute.
- **Session.** Windows that close after a gap of inactivity, such as a user's visit.

**Late events.** Events arrive out of order, because of network delay or retries. A **watermark** says "no events older than T are still expected." Events within an allowed lateness are added to their window. Later ones are dropped or sent to a side output.

**State.** A counter per window lives in the processor's state. Checkpoints save that state periodically, so a restart resumes from the last checkpoint rather than from scratch.

### Trending topics example
Count hashtags per minute with a tumbling window of one minute, and keep the top K per window with a heap. For a global top K across many processors, each processor sends its top candidates to a merge step, or uses a count-min sketch to estimate counts with bounded memory.

### Schema evolution
Events outlive the code that wrote them. Add fields in a backward-compatible way, with defaults. Never rename or remove a field in place. Put a version in each event, so consumers can handle both.

### How to say it
"Order placement publishes OrderPlaced to the event log. A projector maintains the user's feed table from that log, so feed reads are one query. Trending hashtags come from a stream job with one-minute tumbling windows and a watermark of 5 seconds."

### Common mistakes
- Reading the read model right after a write and expecting fresh data.
- Event sourcing as a default, when a plain database and a few events would do.
- Breaking consumers by changing event shapes without versioning.
</details>
