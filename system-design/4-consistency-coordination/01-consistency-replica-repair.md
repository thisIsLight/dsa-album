# 01 Consistency and replica repair
Status: `new`

## Objectives
- **Choose a consistency level** that matches what the business can tolerate.
- **Set quorum sizes** so reads see the latest write under normal operation.
- **Repair replicas after failures** with hinted handoff, read repair and anti-entropy.

```
Consistency
├── Obj 1: level        → strong for money and limits; eventual for feeds and counts
├── Obj 2: quorum       → N replicas, W write acks, R read replies, R + W > N
└── Obj 3: repair       → hinted handoff, read repair, Merkle-tree anti-entropy
```

| # | Canonical use | Objective |
|---|---|---|
| 1 | Design a booking system (no double-booking) | 1 |
| 2 | Design a key-value store (Dynamo-style) | 2 |
| 3 | Design a shopping cart that must survive failures | 3 |

## Triggers
- Money, inventory, seat or booking limits → strong consistency.
- Feeds, profiles, like counts → eventual consistency.
- Writes must succeed during a partition → sloppy quorum with hinted handoff (Dynamo).
- Concurrent writes to the same key → vector clocks, or a clear last-write-wins rule.

## Visual
```
N = 3 replicas, W = 2, R = 2
R + W = 4 > N = 3, so every read overlaps the latest successful write

Dynamo repair
  read repair:    a read sees a stale replica, and updates it
  anti-entropy:   replicas compare Merkle trees, and sync only the ranges that differ
```

## Design template
```
N=3, W=2, R=2 for general data
Money: W=N, reads from the primary, conflicting writes rejected
Feed: W=1, R=1, eventual; repair in the background
Conflicts: vector clocks; return all versions to the application to merge
```

## Complexity
| Item | Cost |
|---|---|
| Quorum write | waits for W acknowledgements |
| Merkle tree comparison | matching roots mean nothing to sync |

## Pitfalls
- Assuming R + W > N guarantees the latest value during failures. Sloppy quorums break that overlap.
- Last-write-wins silently drops concurrent updates. Dynamo accepts this only where merging is safe.
- Confusing "replicated" with "consistent".

## Recall
What does R + W > N guarantee under normal quorum operation?

<details><summary>Answer</summary>

Every read set overlaps every successful write set, so at least one replica in the read holds the newest value.
</details>

## Deep dive
<details><summary>In-depth explanation</summary>

Consistency is about what a reader is allowed to see after a write. Replication makes it a real problem: copies can disagree for a while. This page covers the levels of consistency, how quorums control them, and how Dynamo-style systems stay available and repair themselves.

### Consistency levels
From strongest to weakest:
- **Linearizable.** Every operation appears to take effect at one instant between its start and end. Once a write returns, every later read sees it. Expensive, because replicas must coordinate on each operation.
- **Sequential.** All clients see the operations in one order, but not necessarily real-time order.
- **Causal.** Operations that depend on each other appear in order for everyone. Two unrelated writes can appear in either order.
- **Eventual.** If no new writes happen, all replicas converge eventually. Nothing is promised in between.

### CAP and PACELC, precisely
CAP says that during a network partition, a system must choose between consistency (every read sees the latest write, or fails) and availability (every request gets a response). Partitions happen, so the choice is real when they occur. PACELC adds the everyday trade-off: without a partition, the choice is between latency and consistency, because strong consistency needs more round trips.

### Quorums: N, W, R
With N replicas, a write waits for W acknowledgements and a read asks R replicas and takes the newest version.
- If R + W > N, every read set overlaps every successful write set, so a read sees the newest committed value (under normal operation).
- N=3, W=2, R=2 is the common example.
- W=1, R=1 is fastest and weakest.
- W=N, R=1 makes writes slow and reads fast, and any single failure blocks writes.

Quorums do not give linearizability by themselves. Concurrent writes, failed writes, and sloppy quorums all weaken the guarantee.

### Dynamo's approach to failures
The Dynamo paper describes a store that prefers availability. Each key has a preference list of N nodes on the ring. Three mechanisms keep it running:

**Sloppy quorum and hinted handoff (§4.6).** If a preferred node is down, a write goes to the next healthy node on the ring instead. That node stores the write with a hint naming the intended owner, and hands it back when the owner returns. Writes succeed during failures, at the cost of the overlap guarantee above.

**Vector clocks (§4.4).** Each version carries a list of (node, counter) pairs. Version A is an ancestor of B if A's counters are all less than or equal to B's. If neither is an ancestor, the versions are concurrent, and the system keeps both as siblings. The application merges them. Dynamo's example is a shopping cart: merging two carts loses no items, while last-write-wins would drop one.

**Read repair and anti-entropy (§4.6–4.7).** During a read, the coordinator sees that some replicas are stale, and writes the newest version back to them. This is read repair. For data that is rarely read, anti-entropy runs in the background. Each replica keeps a Merkle tree per key range, a tree of hashes. Two replicas compare root hashes. If equal, nothing to sync. If not, they descend the tree and exchange only the differing ranges.

### Last-write-wins
The simplest conflict rule keeps the version with the latest timestamp. It is easy to build, but concurrent updates silently lose one of them. Use it only where losing an update is acceptable, such as a "last seen" timestamp.

### Choosing per data type
- **Money and inventory.** Strong consistency. Writes go to a leader, or to a quorum with W=N. Reads for decisions come from the leader.
- **Booking limits.** Strong, or a conditional write that rejects a second booking of the same seat.
- **Feeds, counts, profiles.** Eventual. Reads are fast, and staleness of a few seconds is invisible.

### How to say it
"Payments use a leader with synchronous replication. The shopping cart is leaderless with N=3, W=2, R=2, and conflicting versions are merged, as in the Dynamo paper. Feed reads are eventually consistent."

### Common mistakes
- Saying "quorum gives strong consistency" without the sloppy-quorum caveat.
- Using last-write-wins for data where updates must not be lost.
- Describing CAP as a choice you make all the time. It applies during partitions.
</details>
