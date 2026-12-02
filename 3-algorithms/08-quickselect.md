# 08 Quickselect (Kth Largest)
Status: `new`

## Objectives
- **Objective 1: find the kth smallest or largest** element.
- **Objective 2: top K values in any order**: the K nearest or K largest, without sorting them.
- **Objective 3: median or middle value** for odd and even lengths.

```
Quickselect
├── Obj 1: kth element            → partition, keep the side that contains index k
├── Obj 2: top K in any order     → partition at index K, keep the first K slots
└── Obj 3: median                 → kth with k = n / 2 (average two middles for even n)
```

| # | Problem | Objective |
|---|---|---|
| 1 | Kth Largest Element in an Array (215) | 1 |
| 2 | K Closest Points to Origin (973) | 2 |
| 3 | Top K Frequent Elements (347), quickselect version | 2 |

## Triggers
- Kth largest/smallest, median without full sort → quickselect
- Average O(n) selection → quickselect (heap alternative: O(n log k))

## Visual
```
find 3rd smallest in [7, 2, 9, 4, 1]  (k = 2, zero-based)
partition around pivot 4:  [2 1] 4 [7 9]
pivot index 2 == k → answer 4
if pivot index < k → recurse right; if > k → recurse left
```

## Java template
```java
int kthSmallest(int[] a, int k) {          // zero-based k
    int lo = 0, hi = a.length - 1;
    while (true) {
        int p = partition(a, lo, hi);      // returns final index of pivot
        if (p == k) return a[p];
        if (p < k) lo = p + 1; else hi = p - 1;
    }
}
// partition: same as quick sort (randomized pivot)
```

## Complexity
Average O(n), worst O(n²) without random pivot. Space O(1) iterative.

## Pitfalls
- Randomize the pivot; the worst case is real on adversarial input.
- Kth **largest** = kth smallest index `n - k` (zero-based).
- If you need the top K values, not just the kth, a heap of size K is simpler.

## Recall
<details><summary>Answer</summary>

What is the zero-based index for the kth largest in an array of length n? `n - k`.
</details>
