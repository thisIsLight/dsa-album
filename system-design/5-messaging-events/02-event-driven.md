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

## Sources
AlgoMaster 30 concepts (event-driven architecture, CQRS, event sourcing); Grokking building blocks (pub-sub, distributed messaging queue, sharded counters); MIT 6.5840 lecture 14 (concurrency and stream-style ordering).
