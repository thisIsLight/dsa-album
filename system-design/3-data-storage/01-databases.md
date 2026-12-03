# 01 Databases and data modeling
Status: `new`

## Objectives
- **Pick the database type** from the access pattern, not from habit.
- **Model the data from the queries**: write down the reads and writes first.
- **Decide when to denormalize**, and only for a read path you can name.

```
Databases
├── Obj 1: type        → SQL for transactions; key-value, wide column for scale
├── Obj 2: model       → tables and keys from the access patterns
└── Obj 3: denormalize → only a named, slow read path
```

| # | Canonical use | Objective |
|---|---|---|
| 1 | Design a payment system (ACID transactions) | 1 |
| 2 | Design a chat app (message history by conversation) | 2 |
| 3 | Design a social feed (precomputed timelines) | 3 |

## Triggers
- Relationships, transactions, fixed schema → SQL.
- Huge write volume, key lookups, flexible schema → key-value or wide column.
- Documents with varied fields → document store.
- Friends-of-friends traversal → graph database.
- Timestamped metrics → time-series database.
- Similar-meaning search → vector database.

## Visual
```
access pattern              store
user by id                  → key-value (Redis, DynamoDB)
orders + payments           → SQL (Postgres), ACID
events by time              → time-series
friends of friends          → graph
```

## Design template
```
Pick: Postgres for orders. Reason: transactions, joins, fixed schema.
Tables: users(id), orders(id, user_id, status, created_at)
Access pattern: latest orders for a user → index on (user_id, created_at)
Denormalize later, only if a named read path is slow.
```

## Complexity
| Operation | Cost |
|---|---|
| B-tree point lookup | O(log n) |
| Key-value get | O(1) on average |
| Join across large tables | depends on indexes; can be costly |

## Pitfalls
- Choosing NoSQL by default, then needing joins and transactions.
- Modeling entities without asking which queries run.
- Denormalizing before measuring.

## Recall
Name one reason to choose SQL over NoSQL.

<details><summary>Answer</summary>

ACID transactions and joins across related tables, with a fixed schema that must stay consistent, such as payments or bookings.
</details>

## Sources
Hello Interview core concepts (data modeling, indexing); AlgoMaster 30 concepts (databases, SQL vs NoSQL, denormalization); system-design-primer (database section).
