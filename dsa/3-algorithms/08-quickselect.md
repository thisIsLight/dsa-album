# 08 Quickselect (Kth Largest)
Status: `new`
Tags: selection, sorting, divide and conquer
Group: Search and sorting
Book ref: ch. 3.1 and 25/24.5 (randomised selection)

## Objectives
- **Objective 1: find the kth smallest or largest** element without a full sort.
- **Objective 2: top K values in any order**: the K largest or closest, without sorting them.
- **Objective 3: median or middle value** for odd and even lengths.

| # | Problem | Objective |
|---|---|---|
| 1 | Kth Largest Element in an Array (215) | 1 |
| 2 | K Closest Points to Origin (973) | 2 |
| 3 | Top K Frequent Elements (347), quickselect version | 2 |

## Idea
Partition the array around a random pivot, as in quick sort. The pivot ends at its final index `p`. If `p` equals the target index, it is the answer. If the target is smaller, recurse on the left part only; if larger, recurse on the right part only. Discarding one side each time makes the average work linear.

## Real-life usage
- Finding the median salary, latency, or response time in a large dataset, where a full sort is wasteful.
- Keeping the top K results of a search, in any order, before sorting only those K.
- Setting an alert threshold at the 99th percentile of a batch of measurements.
- Choosing the K nearest points to a location.

## Why it works
After partitioning, the pivot has exactly the values smaller than it to its left and larger to its right. So the target element is in the same half the index points to. Each step on average halves the working range, and the expected total work is about 2n.

## Limits
- Worst case O(n²) without randomisation. With a random pivot, the expected cost is linear.
- Modifies the array (partitions it in place). Copy first if the original order matters.
- For a stream, a heap of size K is simpler (page 22).

## Complexity
| Item | Cost |
|---|---|
| Time | O(n) expected, O(n²) worst |
| Space | O(1) iterative |

## Implementation
```java
import java.util.Random;

static final Random RNG = new Random();

// Kth smallest, zero-based k. Modifies a.
static int kthSmallest(int[] a, int k) {
    int lo = 0, hi = a.length - 1;
    while (true) {
        int p = partition(a, lo, hi);
        if (p == k) return a[p];
        if (p < k) lo = p + 1; else hi = p - 1;
    }
}

// Kth largest is the (n - k)th smallest with zero-based k
static int kthLargest(int[] a, int k) {
    return kthSmallest(a, a.length - k);
}

static int partition(int[] a, int lo, int hi) {
    int r = lo + RNG.nextInt(hi - lo + 1);
    int t = a[r]; a[r] = a[hi]; a[hi] = t;
    int pivot = a[hi], i = lo;
    for (int j = lo; j < hi; j++) {
        if (a[j] < pivot) { int s = a[i]; a[i] = a[j]; a[j] = s; i++; }
    }
    int s = a[i]; a[i] = a[hi]; a[hi] = s;
    return i;
}
```

## Variants
| Variant | Change | When to use |
|---|---|---|
| Top K in any order | after partition at index K, the first K slots hold the K smallest | K closest, unordered result |
| Median | kth with k = n/2, average the two middles for even n | median of a batch |
| Heap instead | min-heap of size K | streams, or K much smaller than n |
| Introselect | switch to heap or median-of-medians if depth grows | guaranteed linear worst case |

## Pitfalls
- Randomise the pivot; adversarial input can force O(n²) otherwise.
- The kth largest is index `n − k` (zero-based) in sorted order.
- If you need the K values sorted, sort only those K afterwards.

## Recall
<details><summary>Answer</summary>

Why is the expected time linear rather than n log n? Each partition does work proportional to the current range, and the range shrinks by about half on average, so the work forms a geometric series.
</details>
