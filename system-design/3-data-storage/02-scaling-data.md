# 02 Scaling data
Status: `new`

## Objectives
- **Scale reads with replicas**, and accept that replicas can lag.
- **Scale writes and data size with sharding** on a shard key.
- **Add or remove nodes with consistent hashing**, so only a fraction of keys move.

```
Scaling data
├── Obj 1: reads        → leader with read replicas, replication lag
├── Obj 2: writes/size  → sharding on a shard key
└── Obj 3: resize       → consistent hashing with virtual nodes
```

| # | Canonical use | Objective |
|---|---|---|
| 1 | Design a news feed (many reads per write) | 1 |
| 2 | Design a messaging service (partition by conversation) | 2 |
| 3 | Design a distributed cache that grows over time | 3 |

## Triggers
- Read-heavy, one primary is fine → read replicas.
- Capacity math shows one machine cannot hold the writes or data → shard.
- Nodes are added and removed often → consistent hashing.
- A user must read their own write → read from the primary, or pin the session.

## Visual
```
writes ─► primary ─► replica 1 ─┐
                └─► replica 2 ─┴─► reads (may lag by ms to seconds)

shard = hash(user_id) → shard 0..7

ring: node A, B, C placed on a hash ring
      key K goes to the first node clockwise from its hash
```

## Design template
```
Shard key: user_id (queries are per user, no cross-user joins)
Shards: 8 to start, so you can split later
Replicas: 1 leader + 2 followers; reads may lag
Ring: consistent hashing with virtual nodes for an even spread
```

## Complexity
| Item | Cost |
|---|---|
| Replica read | O(1) lookup, may be stale |
| hash(key) mod N | changing N moves almost every key |
| Consistent hashing | adding a node moves about 1/N of keys |

## Pitfalls
- A shard key that makes one shard hot, such as a celebrity account or today's date.
- Cross-shard joins and transactions become application work.
- Modulo hashing: adding one server reshuffles most of the data.

## Recall
Why does consistent hashing move only a few keys when a node joins?

<details><summary>Answer</summary>

Keys and nodes sit on a ring. A new node takes over only the keys between it and its predecessor on the ring; all other keys stay where they are.
</details>

## Deep dive
<details><summary>In-depth explanation</summary>

Scaling a database has two separate problems. Replication copies the same data to more machines, which scales reads and adds fault tolerance. Partitioning, or sharding, splits the data across machines, which scales writes and total size. Most designs need both, and mixing them up is a common interview mistake.

### Replication
- **Single leader.** One node takes all writes and streams changes to followers. Reads can go to followers. Simple, and the standard setup.
- **Multi-leader.** Several nodes accept writes, usually one per region. Good for multi-region writes, but conflicting writes to the same row must be resolved.
- **Leaderless.** Any replica accepts writes, and a quorum decides what counts as committed. Dynamo-style, covered in the consistency page.

**Synchronous versus asynchronous.** A synchronous follower confirms before the write returns, so no data is lost on leader failure, but the write waits for it. An asynchronous follower lags behind the leader. The lag is usually milliseconds, but it can grow to seconds under load or during a network problem.

**What lag breaks.** A user who writes a comment and then reloads may read from a follower that has not received the write yet, and see the comment missing. Fixes: read your own writes from the leader for a short window after a write, or route a user's reads to the same replica consistently.

**Failover.** If the leader dies, a follower is promoted. Asynchronous replication can lose the last writes the old leader had not sent. Automatic failover can also create two leaders if the old one is only slow, not dead. Fencing, covered in the coordination page, prevents the old leader from writing.

### Partitioning
- **Range partitioning.** Keys are split into ranges, such as A–F, G–M. Range scans are efficient, but sequential keys, like timestamps, send all new writes to the last partition.
- **Hash partitioning.** The key is hashed, and the hash picks the partition. Writes spread evenly, but range queries must go to every partition.
- **Compound keys.** Hash by one part, sort by another. For example, partition by `user_id` and sort by `created_at`. All of a user's data sits together, and time-range queries stay efficient within a user.

The **shard key** is the most important decision. It should spread load evenly, and most queries should touch one shard. A shard key that makes one shard hot, such as a celebrity account or the current date, undoes the benefit.

### Rebalancing and consistent hashing
Adding a shard should move only a fraction of the data. With `hash(key) mod N`, changing N moves almost every key. Consistent hashing places nodes and keys on a ring. A key belongs to the first node clockwise from its position. Adding a node moves only the keys between it and its predecessor, about 1/N of the total.

Virtual nodes give each physical node many points on the ring. This evens out the load, and it lets a stronger machine own more points. The Dynamo paper uses this design (§4.2): it places each physical node at multiple positions, and it notes that the number of virtual nodes per node can vary with capacity.

### Secondary indexes across shards
An index on a field that is not the shard key is hard. Two designs:
- **Local index.** Each shard indexes its own rows. A query for that field must ask every shard and merge the results (scatter-gather). Writes stay simple.
- **Global index.** The index is itself partitioned by the indexed value, so a query goes to one index shard. Reads are fast, but a write may update index shards on other machines.

### Cross-shard work
Joins and transactions across shards need application logic or distributed transactions. Design so that the common path stays inside one shard.

### How to say it
"I'd start with one leader and two read replicas, and route a user's reads to the leader briefly after a write. Shard by user ID when the numbers require it, using consistent hashing so adding a shard moves about a sixth of the data."

### Common mistakes
- Sharding before the capacity math says so.
- A sequential shard key, such as a timestamp, which sends all writes to one shard.
- Ignoring replication lag in the user experience.
</details>
