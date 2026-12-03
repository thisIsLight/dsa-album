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

## Sources
MIT 6.5840 lecture 11 (distributed transactions) and lectures 12 and 14 (Spanner, FaRM); AlgoMaster 30 concepts (outbox, saga); Grokking building blocks (transactions in payment design).
