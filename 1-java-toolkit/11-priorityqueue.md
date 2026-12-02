# 11 PriorityQueue
Status: `new`

## Objectives
- **Objective 1: repeatedly extract the min or max**.
- **Objective 2: keep the top K** with a heap of size K.
- **Objective 3: drive a greedy or graph frontier**: Dijkstra, merging sorted streams.

```
PriorityQueue
├── Obj 1: extract extreme   → offer, poll, peek
├── Obj 2: top K             → min-heap of size K for largest K
└── Obj 3: frontier          → PriorityQueue<int[]> by distance or head value
```

| # | Canonical use | Objective |
|---|---|---|
| 1 | Kth Largest Element in a Stream (703) | 2 |
| 2 | Merge K Sorted Lists (23) | 3 |
| 3 | Network Delay Time (743) | 3 |
| 4 | Last Stone Weight (1046) | 1 |

## Triggers
- Top K, K-way merge, always-get-smallest or largest → `PriorityQueue`
- Dijkstra's next-closest node → `PriorityQueue<int[]>`
- Running median → two heaps (see Algorithms and patterns: heap patterns)

## Visual
```
Binary min-heap stored in an array (default: smallest at root)

            1
         /     \
       3         2
      /  \      /
     7    4    5

array: [1, 3, 2, 7, 4, 5]
parent(i) = (i-1)/2     children: 2i+1, 2i+2
peek()  → 1 (root)       poll() → 1, then re-heapify
```

## Java template
```java
// Min-heap (default)
PriorityQueue<Integer> minPq = new PriorityQueue<>();
// Max-heap
PriorityQueue<Integer> maxPq = new PriorityQueue<>(Comparator.reverseOrder());

minPq.offer(x);
minPq.peek();        // min, null if empty
minPq.poll();        // remove min, null if empty
minPq.size();

// Pairs: Dijkstra {node, dist}, sorted by dist
PriorityQueue<int[]> pq = new PriorityQueue<>((a, b) -> Integer.compare(a[1], b[1]));
pq.offer(new int[]{node, dist});
int[] top = pq.poll();

// Top K largest: keep a min-heap of size k
for (int x : nums) {
    pq.offer(x);
    if (pq.size() > k) pq.poll();   // evict smallest
}
```

## Complexity
| Operation | Time |
|---|---|
| `offer`, `poll` | O(log n) |
| `peek`, `size` | O(1) |
| build from n items | O(n) via constructor; O(n log n) via repeated offer |
| iteration | arbitrary order, not sorted |

## Pitfalls
- Iterating a PriorityQueue gives heap order, not sorted order. Use `poll` repeatedly to get sorted output.
- `(a, b) -> a[1] - b[1]` overflows for large values. Use `Integer.compare`.
- `pq.remove(obj)` is O(n). Lazy deletion (skip stale entries on poll) is the usual interview approach.
- Top K largest uses a **min**-heap of size k; top K smallest uses a **max**-heap of size k.

## Recall
<details><summary>Answer</summary>

Which heap do you use to find the K largest elements, and why? A min-heap of size K. Keep the K largest; when the heap grows past K, poll the smallest.
</details>
