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

## Sources
Hello Interview core concepts (sharding, consistent hashing); Dynamo paper §4.2 (consistent hashing with virtual nodes); AlgoMaster 30 concepts (replication, sharding).
