# 02 Coordination and failure detection
Status: `new`

## Objectives
- **Elect one leader safely** with a consensus protocol such as Raft or Paxos.
- **Detect failed nodes** with heartbeats and gossip.
- **Prevent split brain** with leases and fencing tokens.

```
Coordination
├── Obj 1: leader       → Raft or Paxos, majority commits
├── Obj 2: membership   → heartbeats, gossip
└── Obj 3: safety      → lease with expiry, fencing token on each write
```

| # | Canonical use | Objective |
|---|---|---|
| 1 | Design a config service (ZooKeeper-style) | 1 |
| 2 | Design a distributed cache cluster (membership) | 2 |
| 3 | Design a job scheduler (one worker per job) | 3 |

## Triggers
- One writer must be chosen → leader election with Raft or a coordination service.
- Many nodes need a shared view of who is alive → gossip with failure suspicion.
- Two nodes might both think they are leader → fencing token.
- A distributed lock → a lease with expiry, never a permanent lock.

## Visual
```
nodes: A B C D E
gossip: each node pings two random peers each second
A hears nothing from B for 5 s → marks B suspect → gossips "B suspect"

leader election: a majority (3 of 5) grants leadership
lock: lease 10 s, fencing token 41 → 42 on the next grant
  old holder writes with token 41 → storage rejects it
```

## Design template
```
Leader: Raft group of 3 or 5 nodes (majority commits)
Heartbeat: every 1 s; suspect after 5 s; dead after 30 s
Membership: gossip, so nodes converge over several rounds
Lock: lease 10 s plus fencing token on every protected write
```

## Complexity
| Item | Cost |
|---|---|
| Raft commit | one round trip to a majority |
| Gossip spread | about log(n) rounds to reach all nodes |

## Pitfalls
- Clusters of even size gain nothing from the extra node and can stall on a split.
- A lock without expiry blocks everyone if its holder crashes.
- Treating a slow node as dead. That can produce two leaders.

## Recall
Why does a lock need a fencing token?

<details><summary>Answer</summary>

A paused client can wake up after its lease expired and still write. The storage rejects any write with an older token, so the stale client cannot corrupt data.
</details>

## Sources
Dynamo paper §4.8 (membership and failure detection); MIT 6.5840 lectures 4, 6–7 (Paxos, Raft) and lecture 9 (ZooKeeper); AlgoMaster 30 concepts (consensus, leader election, locks).
