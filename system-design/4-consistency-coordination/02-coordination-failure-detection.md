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

## Deep dive
<details><summary>In-depth explanation</summary>

Coordination is how a set of machines agrees on one thing: who is the leader, which nodes are alive, who holds a lock. The hard part is that a silent node might be dead or only slow, and the other machines cannot tell which.

### Why a majority
If a cluster of five nodes splits into groups of two and three, only the group of three can form a majority, so only that group can elect a leader or commit a write. Two groups can never both hold a majority, so split brain is impossible. This is the central idea behind Raft and Paxos.

### Raft in brief
Raft, covered in MIT 6.5840 lectures 6 and 7, works in terms (numbered epochs):
1. **Leader election.** A follower that hears no heartbeat for a random timeout (say 150–300 ms) becomes a candidate, increments the term, and asks for votes. A candidate with a majority becomes leader. Random timeouts make simultaneous candidates rare.
2. **Log replication.** The leader appends each command to its log and sends it to followers. An entry is committed once a majority has stored it. Only committed entries are applied to the state machine.
3. **Safety.** A candidate's log must be at least as up to date as a majority's before it can win, so a committed entry is never lost.

Paxos reaches the same guarantee with two phases (prepare and accept) run by proposers and acceptors. It is harder to implement, which is why Raft was designed.

### Failure detection
- **Heartbeats.** Each node sends a message every second. A missing heartbeat for a timeout marks the node suspect. The timeout trades speed against false alarms: too short and a GC pause looks like death; too long and recovery is slow.
- **Phi accrual.** Instead of a fixed timeout, it estimates the probability the node is dead from the recent heartbeat history. Used by Cassandra and Akka.
- **Gossip.** Each node periodically exchanges its membership view with a few random peers. Information spreads in about log(n) rounds, so a 1,000-node cluster learns of a failure in around 10 rounds. Dynamo uses gossip for membership and to spread the ring layout (§4.8).

### Locks, leases and fencing
A lock held forever blocks everyone when its holder crashes. A **lease** expires after a set time, so the lock frees itself.

But a lease alone is not safe. A client can pause (a long garbage collection, a network stall), let the lease expire, have another client take the lock, then wake up and write. The fix is a **fencing token**: every grant returns a number that increases with each grant, and the protected storage rejects any write with a smaller number than it has seen. The paused client's stale write is refused.

ZooKeeper provides this with ephemeral nodes (deleted when the session ends) and watches (notifications when a node changes), plus sequential node numbers that serve as fencing tokens.

### Split brain and fencing a leader
An old leader can think it is still leader after a new one is elected. Quorum-based commits protect the log, since the old leader cannot commit without a majority. For external effects, such as writing to a disk or calling a payment provider, the fencing token is the defense. Some systems also power off the old leader before promoting a new one (STONITH: shoot the other node in the head).

### How to say it
"Three nodes run Raft, so a single failure keeps a majority. Heartbeats time out after about five seconds. The leader's lock comes with a lease and a fencing token, so a paused client cannot write after its lease expires."

### Common mistakes
- Even-sized clusters. Four nodes tolerate no more failures than three.
- Locks without expiry.
- Treating a slow node as dead, which can produce two leaders.
</details>
