# 12 Heap Patterns: Top K, K-way Merge, Median
Status: `new`
Tags: heap, top K, stream
Group: Greedy and scheduling
Book ref: ch. 4.5 (priority queue), 3.1 (sorting)
Java tool: [PriorityQueue](../1-java-toolkit/11-priorityqueue.md)

## Objectives
- **Objective 1: top K** largest or smallest from a stream or array.
- **Objective 2: K-way merge** of sorted sources.
- **Objective 3: running median** from two heaps.
- **Objective 4: greedy by the largest or smallest available item**: repeatedly take the extreme.

| # | Problem | Objective |
|---|---|---|
| 1 | Kth Largest Element in a Stream (703) | 1 |
| 2 | Top K Frequent Elements (347) | 1 |
| 3 | Merge K Sorted Lists (23) | 2 |
| 4 | Find Median from Data Stream (295) | 3 |
| 5 | Last Stone Weight (1046) | 4 |

## Idea
A heap gives the smallest (or largest) element in O(1) and inserts or removes in O(log n). Keep a heap of size K to hold the K best seen so far, a heap of the current front of each sorted list to merge lists, or two heaps split at the median to track the middle of a stream.

## Real-life usage
- Leaderboards and top-N lists over a stream of scores.
- Merging sorted logs from many servers into one timeline.
- Live median latency on a dashboard, updated as each request finishes.
- Scheduling: always work on the most urgent or most expensive pending job.

## Why it works
For top K largest, the heap's root is the smallest of the K kept values. A new value larger than the root replaces it, so the heap always holds the K largest seen. For the median, the two heaps keep every low value below every high value and sizes within one, so the top of one heap (or the average of both tops) is the median.

## Limits
- Top K over a stored array can also use quickselect (page 08), which is linear on average.
- K-way merge costs O(N log K), and needs the K sources to be sorted.
- The running median needs both heaps to rebalance on every insert, so it costs O(log n) per insert.

## Complexity
| Problem | Time | Space |
|---|---|---|
| Top K | O(n log K) | O(K) |
| K-way merge | O(N log K) | O(K) |
| Running median | O(log n) per insert, O(1) per query | O(n) |

## Implementation
```java
// Kth largest in an array using a min-heap of size k
static int findKthLargest(int[] nums, int k) {
    PriorityQueue<Integer> pq = new PriorityQueue<>();
    for (int x : nums) {
        pq.offer(x);
        if (pq.size() > k) pq.poll();   // evict the smallest of the top k
    }
    return pq.peek();
}

// Merge K sorted lists: heap of {value, listIndex, elementIndex}
static List<Integer> mergeSorted(int[][] lists) {
    PriorityQueue<int[]> h = new PriorityQueue<>(Comparator.comparingInt(a -> a[0]));
    for (int i = 0; i < lists.length; i++)
        if (lists[i].length > 0) h.offer(new int[]{lists[i][0], i, 0});
    List<Integer> out = new ArrayList<>();
    while (!h.isEmpty()) {
        int[] t = h.poll();
        out.add(t[0]);
        if (t[2] + 1 < lists[t[1]].length)
            h.offer(new int[]{lists[t[1]][t[2] + 1], t[1], t[2] + 1});
    }
    return out;
}

// Running median with two heaps
static class MedianFinder {
    private final PriorityQueue<Integer> low = new PriorityQueue<>(Comparator.reverseOrder());
    private final PriorityQueue<Integer> high = new PriorityQueue<>();
    void add(int x) {
        low.offer(x);
        high.offer(low.poll());          // keep every low value at or below every high value
        if (high.size() > low.size()) low.offer(high.poll());
    }
    double median() {
        return low.size() > high.size() ? low.peek() : (low.peek() + high.peek()) / 2.0;
    }
}
```

## Variants
| Variant | Change | When to use |
|---|---|---|
| Top K frequent | count first, heap of `{count, value}` | most common items |
| Last stone weight | max-heap, pop two, push difference | greedy smash |
| Sliding window median | two heaps with lazy deletion | median over a moving window |
| Heap of arrays | store `{value, index}` pairs | merging several sorted sources |

## Pitfalls
- Top K largest uses a min-heap, not a max-heap. Its root is the one to evict.
- Median average: `/ 2.0` avoids integer division.
- Merge: check list bounds before taking the next element.
- Java `PriorityQueue` with `Integer` compares boxed values. Use `Comparator.comparingInt` for `int[]` entries.

## Recall
<details><summary>Answer</summary>

Why is the top-K-largest heap a min-heap? Its root is the smallest of the K largest kept so far. When a bigger value arrives, the root is the value to evict.
</details>
