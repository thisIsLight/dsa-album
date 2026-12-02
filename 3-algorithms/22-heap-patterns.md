# 22 Heap Patterns: Top K, K-way Merge, Median
Status: `new`
Java tool: [PriorityQueue](../1-java-toolkit/11-priorityqueue.md)

## Objectives
- **Objective 1: top K** largest or smallest from a stream or array.
- **Objective 2: K-way merge** of sorted sources.
- **Objective 3: running median** from two heaps.
- **Objective 4: greedy by largest or smallest available item**: repeatedly take the extreme.

```
Heap patterns
├── Obj 1: top K                 → size-K heap, evict the extreme
├── Obj 2: K-way merge           → min-heap of current heads, advance the popped source
├── Obj 3: running median        → max-heap (low) + min-heap (high), sizes differ by ≤ 1
└── Obj 4: greedy extreme pick   → pop max, act, push result back
```

| # | Problem | Objective |
|---|---|---|
| 1 | Kth Largest Element in a Stream (703) | 1 |
| 2 | Top K Frequent Elements (347) | 1 |
| 3 | Merge K Sorted Lists (23) | 2 |
| 4 | Find Median from Data Stream (295) | 3 |
| 5 | Last Stone Weight (1046) | 4 |

## Triggers
- K largest or smallest → heap of size K
- Merge K sorted lists or streams → min-heap of heads
- Running median → two heaps (max-heap low half, min-heap high half)

## Visual
```
Running median: two heaps
low (max-heap):  [2, 1]     high (min-heap): [5, 7]
median = low.peek()           (odd count)
median = avg(low.peek(), high.peek())   (even count)
Invariant: every low ≤ every high, sizes differ by ≤ 1.
```

## Java template
```java
// Top K largest (min-heap of size k)
PriorityQueue<Integer> pq = new PriorityQueue<>();
for (int x : nums) { pq.offer(x); if (pq.size() > k) pq.poll(); }
return pq.peek();                         // kth largest

// Merge K sorted lists (heads as {value, listIndex, elementIndex})
PriorityQueue<int[]> h = new PriorityQueue<>((a, b) -> Integer.compare(a[0], b[0]));
for (int i = 0; i < lists.length; i++)
    if (lists[i].length > 0) h.offer(new int[]{lists[i][0], i, 0});
while (!h.isEmpty()) {
    int[] t = h.poll();
    out.add(t[0]);
    if (t[2] + 1 < lists[t[1]].length)
        h.offer(new int[]{lists[t[1]][t[2] + 1], t[1], t[2] + 1});
}

// Running median
PriorityQueue<Integer> low = new PriorityQueue<>(Comparator.reverseOrder());
PriorityQueue<Integer> high = new PriorityQueue<>();
void add(int x) {
    low.offer(x);
    high.offer(low.poll());
    if (high.size() > low.size()) low.offer(high.poll());
}
double median() {
    return low.size() > high.size() ? low.peek() : (low.peek() + high.peek()) / 2.0;
}
```

## Complexity
Top K: O(n log k). Merge K lists: O(N log K), N = total elements. Median: O(log n) per add, O(1) per query.

## Pitfalls
- Top K largest uses a min-heap, not a max-heap.
- Median average: `/ 2.0` to avoid integer division.
- Merge: check list bounds before taking the next element.

## Recall
<details><summary>Answer</summary>

Why is the top-K-largest heap a min-heap? The root is the smallest of the K largest kept so far; when a bigger value arrives, the root is the one to evict.
</details>
