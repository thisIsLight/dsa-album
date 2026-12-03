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

## Deep dive
<details><summary>In-depth explanation</summary>

The database choice follows from the access pattern and the consistency the business needs. Most interview answers fail in one of two ways: they pick a store without naming the queries, or they model entities without asking how the data is read.

### How storage engines work
Two designs cover most databases:

- **B-tree.** Data lives in fixed-size pages arranged in a balanced tree. Reads and range scans are fast, O(log n) for a point lookup. Writes update pages in place. Most relational databases (Postgres, MySQL InnoDB) use this.
- **LSM tree (log-structured merge tree).** Writes go to an in-memory buffer, then to sorted files on disk, which are merged in the background (compaction). Writes are very fast, because they are sequential. Reads may check several files, so Bloom filters help skip files that cannot contain the key. Cassandra, RocksDB and LevelDB use this.

Rule of thumb: B-trees suit read-heavy workloads with many lookups, and LSM trees suit write-heavy workloads.

### ACID
- **Atomicity.** A transaction's writes all happen or none do.
- **Consistency.** Constraints hold before and after the transaction.
- **Isolation.** Concurrent transactions behave as if run one at a time, to the level chosen. Read committed prevents dirty reads. Repeatable read prevents changes to rows already read. Serializable prevents every anomaly, at the highest cost.
- **Durability.** Committed data survives a crash, usually through a write-ahead log.

### Choosing a model
- **Relational (SQL).** Tables, keys, joins and constraints. Right when data is related and must be consistent, such as orders, payments and bookings.
- **Key-value.** Get and put by key. Very fast and easy to scale. Right for sessions, carts and caches. Poor for queries on other fields.
- **Document.** A JSON-like object per key, with flexible fields. Good for product catalogs and content where each item differs.
- **Wide column.** Rows with a partition key, and clustering columns that sort rows inside a partition. Right for time-ordered data per entity, such as messages per conversation. Queries must match the partition key.
- **Graph.** Nodes and edges, traversed directly. Right for "friends of friends" when the depth varies.
- **Time series.** Timestamped points, with compression and retention built in. Right for metrics.
- **Vector.** Stores embeddings and finds nearest neighbours. Right for semantic search.

### Modeling from queries
Write the access patterns first:
- "Latest 20 orders for a user" suggests an index on `(user_id, created_at)`.
- "Messages in a conversation, newest first" suggests a wide-column table partitioned by `conversation_id` and clustered by time.

Then design tables or keys around those queries. A query that needs a join across many tables is a sign the model should change, or that the store is wrong.

### Normalization and denormalization
Normalized data stores each fact once, so writes stay consistent. Denormalized data copies facts into the places they are read, so reads are cheap but writes must update every copy. Start normalized. Denormalize one named read path when measurement shows it is slow.

### How to say it
"Orders need transactions, so Postgres. The main query is recent orders by user, so I index on user and time. If the feed later needs fast reads of joined data, I'd denormalize that one path."

### Common mistakes
- Choosing NoSQL by default and then needing transactions or joins.
- Modeling entities before asking the queries.
- Denormalizing before measuring.
</details>
