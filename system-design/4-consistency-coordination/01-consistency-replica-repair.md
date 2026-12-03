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

## Sources
Dynamo paper (partitioning, quorums, vector clocks, hinted handoff, Merkle trees, membership, §4.2–4.8); Hello Interview core concepts (CAP and consistency); MIT 6.5840 lecture 8 (linearizability).
