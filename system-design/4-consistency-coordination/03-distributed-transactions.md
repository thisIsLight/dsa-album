# 03 Distributed transactions
Status: `new`

## Objectives
- **Keep related writes across services consistent** with a saga and compensations.
- **Know when two-phase commit is worth its cost**: short transactions with one owner.
- **Publish events reliably** with the outbox pattern.

```
Distributed transactions
├── Obj 1: multi-service  → saga: each step, plus a compensation
├── Obj 2: strict commit  → two-phase commit (rare, costly)
└── Obj 3: events         → outbox: write the event in the same transaction
```

| # | Canonical use | Objective |
|---|---|---|
| 1 | Design a ride booking with payment (saga) | 1 |
| 2 | Design a bank transfer between two ledgers | 2 |
| 3 | Design an order service that emits events | 3 |

## Triggers
- Booking a flight, hotel and payment across services → saga with compensations.
- Update the database and publish an event without losing either → outbox pattern.
- Two databases must commit together, briefly → two-phase commit.
- A step may run twice → idempotency key per step.

## Visual
```
Saga:    reserve seat ✓ → charge card ✗
         compensate: release seat

Outbox:  BEGIN
           write order
           write outbox row (event)
         COMMIT
         relay reads outbox → publishes → marks row sent
```

## Design template
```
Steps: reserve → charge → confirm
Failure at step N: run compensations N-1 … 1, in reverse
Each step takes an idempotency key, so retries are safe
Event: outbox table, written in the same transaction as the business change
```

## Complexity
| Item | Cost |
|---|---|
| Two-phase commit | two round trips; blocks if the coordinator fails |
| Saga | no global lock; ends in a consistent state eventually |

## Pitfalls
- Two-phase commit across slow services holds locks for a long time.
- Compensations that are not idempotent can undo twice.
- Publishing the event before the database commit. A crash then leaves an event with no order.

## Recall
Why is the outbox row written in the same transaction as the order?

<details><summary>Answer</summary>

The order and its event commit together or not at all. No event is lost, and no event exists without its order.
</details>

## Deep dive
<details><summary>In-depth explanation</summary>

A transaction across several services or databases must either finish everywhere or be undone everywhere. The two main approaches are two-phase commit, which holds locks until all parties agree, and sagas, which accept short inconsistency and repair it with compensating actions.

### Two-phase commit (2PC)
A coordinator asks every participant to commit.
1. **Prepare.** Each participant writes its changes to a log, locks the affected rows, and votes yes or no.
2. **Commit or abort.** If all voted yes, the coordinator logs the decision and tells everyone to commit. Any no means abort.

The atomicity guarantee is strong, but the cost is high:
- Locks are held across two round trips, so slow participants block others.
- If the coordinator crashes after prepare, participants that voted yes must wait for it. They cannot decide alone. This is the blocking problem.
- Three-phase commit adds a step to avoid blocking, but it still fails under network partitions, so it is rarely used.

Spanner and FaRM run distributed transactions with 2PC-style commits, backed by replicated logs and fast clocks (Spanner's TrueTime bounds clock uncertainty). That works inside one system that controls all the machines, which is different from coordinating unrelated services.

### Sagas
A saga splits the business transaction into local steps. Each step commits on its own. If a later step fails, the saga runs compensations for the steps that already committed, in reverse order.

Example: reserve a seat, charge a card, confirm the booking.
- If the charge fails: release the seat.
- If confirmation fails after the charge: refund, then release the seat.

Compensations are not rollbacks. The seat was briefly visible as taken, and the refund is a new transaction on the card. Design the business to accept that.

**Choreography.** Each service listens for events and reacts. No central controller. Easy to start, hard to follow when many services are involved.

**Orchestration.** A central saga coordinator calls each step and decides the compensations. Easier to read and to change, with one more component to run.

Every step and every compensation must be idempotent, so a retry after a timeout does nothing twice.

### The transactional outbox
A service often needs to update its database and publish an event. Doing both directly can lose one: the database commits and the publish fails, or the reverse. The outbox pattern fixes this:
1. In one local transaction, write the business row and an outbox row describing the event.
2. A relay process reads new outbox rows and publishes them, then marks them sent. Or change data capture streams the outbox table to the message broker.

Delivery is at least once, so consumers must deduplicate by event ID.

### Isolation between sagas
Sagas do not isolate from one another. Another request can see the seat as reserved before the saga finishes. Common fixes: a semantic lock (the row is marked `pending` and other requests treat it as unavailable), or checking state again before each step.

### How to say it
"The booking spans three services, so it's a saga with orchestration. Each step is idempotent, and each has a compensation. The order service writes its event to an outbox in the same transaction, so the event can't be lost."

### Common mistakes
- Two-phase commit across unrelated services over slow networks.
- Compensations that are not idempotent.
- Publishing an event before the database commit.
</details>
