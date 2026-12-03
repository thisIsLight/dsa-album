# 07 Bucket Sort and Counting Sort
Status: `new`

## Objectives
- **Objective 1: sort small-range integers** in O(n + k) with counts, no comparisons.
- **Objective 2: sort by frequency**: bucket items by count, then read buckets from high to low.
- **Objective 3: bucket by value range**: place items into equal-width buckets and reason about gaps.

```
Counting and bucket sort
├── Obj 1: small-range sort       → count[v]++, then write v count[v] times
├── Obj 2: frequency buckets      → bucket[f] holds values with frequency f
└── Obj 3: range buckets          → bucket = (x − min) × B / (max − min + 1)
```

| # | Problem | Objective |
|---|---|---|
| 1 | Sort Colors (75), counting version | 1 |
| 2 | Top K Frequent Elements (347), bucket version | 2 |
| 3 | Maximum Gap (164) | 3 |

## Triggers
- Values in a small known range (e.g., 0..k) → counting sort, O(n + k)
- Values uniformly distributed in [0, 1) → bucket sort
- "Sort without comparisons" → counting/radix family

## Visual
```
Counting sort, values in 0..4
input:  [3, 1, 4, 1, 0]
count:  [1, 2, 0, 1, 1]      count[v] = occurrences of v
output: [0, 1, 1, 3, 4]

Bucket sort, values in [0,1)
buckets: [0.1 0.2] [0.5] [0.8 0.9]   sort each bucket, concatenate
```

## Java template
```java
// Counting sort for values in [0, k]
int[] count = new int[k + 1];
for (int x : a) count[x]++;
int idx = 0;
for (int v = 0; v <= k; v++)
    while (count[v]-- > 0) a[idx++] = v;
```

## Complexity
Counting: O(n + k) time, O(k) space, stable if done with prefix sums. Bucket: O(n) average for uniform input, O(n²) worst.

## Pitfalls
- Counting sort is wasteful when k is much larger than n.
- Bucket sort assumes uniform distribution; skewed data collapses to one bucket.
- Negative values: shift by the minimum before indexing.

## Recall
<details><summary>Answer</summary>

Why does counting sort need no comparisons? It counts occurrences and writes each value out count times; position is determined by value, not by comparing.
</details>
