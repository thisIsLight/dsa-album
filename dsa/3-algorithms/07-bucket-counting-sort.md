# 07 Bucket Sort and Counting Sort
Status: `new`
Tags: sorting, counting
Group: Search and sorting
Book ref: ch. 3.1 (counting sort)

## Objectives
- **Objective 1: sort small-range integers in O(n + k)** using counts, without comparisons.
- **Objective 2: sort by frequency**: group values into buckets by how often they occur.
- **Objective 3: bucket by value range**: place items into equal-width buckets, sort each, and concatenate.

| # | Problem | Objective |
|---|---|---|
| 1 | Sort Colors (75), counting version | 1 |
| 2 | Top K Frequent Elements (347), bucket version | 2 |
| 3 | Maximum Gap (164) | 3 |

## Idea
If values come from a small known range, count how often each value occurs, then write the values out in order. No comparisons are needed, because each value's position is known from its count. Bucket sort extends this idea: spread values into buckets by range, then sort within each small bucket.

## Real-life usage
- Sorting survey answers on a fixed scale (1 to 5 stars).
- Ordering items by age, percentage, or score, where the range is small and known.
- Building a histogram and reading it in order.
- Sorting uniformly spread data such as sensor readings in a fixed range.

## Why it works
Counting sort is correct because each value has a fixed place among the sorted output: all smaller values come first, then equal values in count order. Bucket sort works when each bucket holds only a few items, so sorting each bucket is cheap; uniform data keeps the buckets small.

## Limits
- Counting sort needs the range k to be small. Memory is O(k), so a range of 10⁹ is impossible.
- Bucket sort degrades to O(n²) if all values land in one bucket.
- Values must be integers (counting) or have a known distribution (bucket).

## Complexity
| Item | Counting sort | Bucket sort |
|---|---|---|
| Time | O(n + k) | O(n) average, O(n²) worst |
| Space | O(k) | O(n + buckets) |
| Stable | yes, with prefix sums | depends on bucket sort |

## Implementation
```java
// Counting sort for values in [0, k]
static void countingSort(int[] a, int k) {
    int[] count = new int[k + 1];
    for (int x : a) count[x]++;
    int idx = 0;
    for (int v = 0; v <= k; v++)
        while (count[v]-- > 0) a[idx++] = v;
}

// Top K frequent elements with buckets indexed by frequency
static int[] topKFrequent(int[] nums, int k) {
    Map<Integer, Integer> freq = new HashMap<>();
    for (int x : nums) freq.merge(x, 1, Integer::sum);
    List<List<Integer>> bucket = new ArrayList<>();
    for (int i = 0; i <= nums.length; i++) bucket.add(new ArrayList<>());
    for (Map.Entry<Integer, Integer> e : freq.entrySet())
        bucket.get(e.getValue()).add(e.getKey());
    int[] out = new int[k];
    int idx = 0;
    for (int f = nums.length; f >= 1 && idx < k; f--)
        for (int x : bucket.get(f))
            if (idx < k) out[idx++] = x;
    return out;
}
```

## Variants
| Variant | Change | When to use |
|---|---|---|
| Negative values | shift by the minimum before indexing | values below zero |
| Stable counting | prefix sums, write from the back | sorting records by a key |
| Radix sort | counting sort per digit, least significant first | large integers with small digit range |
| Bucket by range | `bucket = (x − min) × B / (max − min + 1)` | roughly uniform real values |

## Pitfalls
- Counting sort wastes time and memory when k is much larger than n.
- Bucket sort assumes spread-out data. Skewed data puts most values in one bucket.
- Negative values need a shift before indexing an array.

## Recall
<details><summary>Answer</summary>

Why does counting sort need no comparisons? Each value's counts tell exactly how many copies to write, so its position follows from its value instead of from comparing elements.
</details>
