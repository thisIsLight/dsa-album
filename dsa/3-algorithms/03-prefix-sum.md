# 03 Prefix Sum
Status: `new`
Tags: prefix sum, array, range query
Group: Search and sorting
Book ref: ch. 9.1, 9.4 (difference arrays)
Java tool: [HashMap](../1-java-toolkit/05-hashmap.md), [Arrays](../1-java-toolkit/14-arrays-utility.md)

## Objectives
- **Objective 1: answer range sums** in O(1) after O(n) preprocessing.
- **Objective 2: count subarrays with a target sum** by pairing prefix sums with a hash map.
- **Objective 3: apply many range updates** with a difference array, then recover values with one prefix pass.
- **Objective 4: product of all elements except one** with prefix and suffix products.

| # | Problem | Objective |
|---|---|---|
| 1 | Range Sum Query, Immutable (303) | 1 |
| 2 | Subarray Sum Equals K (560) | 2 |
| 3 | Corporate Flight Bookings (1109) | 3 |
| 4 | Product of Array Except Self (238) | 4 |

## Idea
Store running totals: `pre[i]` is the sum of the first `i` elements. Any range sum is then a difference of two stored totals, `pre[r+1] - pre[l]`. For counting subarrays with sum k, a subarray `[i..j]` has sum k exactly when the prefix at `j` minus the prefix at `i-1` equals k, so the hash map counts earlier prefixes.

## Real-life usage
- Finance: total spent between two dates from a list of daily totals.
- Analytics dashboards: sums over any time window from precomputed cumulative counts.
- Booking systems: applying a block of seat reservations to a range of flights in one pass.
- Game scoring: total points between two round numbers.

## Why it works
Subtracting two prefix totals removes everything before the range and keeps exactly the range. For counting, two prefixes `i` and `j` differ by k exactly when the elements between them sum to k. A hash map gives the count of earlier prefixes with the right value in O(1). Difference arrays work in reverse: a change at position `l` shows up as a jump in the running total, and a matching change at `r+1` undoes it.

## Limits
- Static arrays are the easy case. Frequent point updates need a Fenwick tree (page 16 in the data-structure section).
- Sums can exceed `int`; use `long`.
- Prefix products cannot divide by zero. Use prefix and suffix products when zeros exist.

## Complexity
| Item | Cost |
|---|---|
| Build | O(n) |
| Range sum query | O(1) |
| Count subarrays with sum k | O(n) time, O(n) space |

## Implementation
```java
// Range sums
long[] pre = new long[n + 1];
for (int i = 0; i < n; i++) pre[i + 1] = pre[i] + a[i];
long rangeSum(int l, int r) { return pre[r + 1] - pre[l]; }   // inclusive [l, r]

// Count subarrays with sum == k
static int subarraySum(int[] a, int k) {
    Map<Long, Integer> seen = new HashMap<>();
    seen.put(0L, 1);                 // empty prefix, so subarrays starting at 0 count
    long run = 0;
    int count = 0;
    for (int x : a) {
        run += x;
        count += seen.getOrDefault(run - k, 0);
        seen.merge(run, 1, Integer::sum);
    }
    return count;
}

// Difference array: add v to every index in [l, r] for many updates
static int[] applyUpdates(int n, int[][] updates) {    // {l, r, v}
    int[] diff = new int[n + 1];
    for (int[] u : updates) {
        diff[u[0]] += u[2];
        diff[u[1] + 1] -= u[2];
    }
    int[] out = new int[n];
    int run = 0;
    for (int i = 0; i < n; i++) {
        run += diff[i];
        out[i] = run;
    }
    return out;
}

// Product of array except self, no division
static int[] productExceptSelf(int[] a) {
    int n = a.length;
    int[] out = new int[n];
    out[0] = 1;
    for (int i = 1; i < n; i++) out[i] = out[i - 1] * a[i - 1];   // prefix products
    int suffix = 1;
    for (int i = n - 1; i >= 0; i--) {
        out[i] *= suffix;                                        // times suffix product
        suffix *= a[i];
    }
    return out;
}
```

## Variants
| Variant | Change | When to use |
|---|---|---|
| 2D prefix sum | `S[r][c]` with inclusion–exclusion | sum over a rectangle |
| Count subarrays with sum divisible by k | store `prefix mod k` in the map | remainder-based counting |
| Longest subarray with sum k | store the first index of each prefix | longest rather than count |
| Difference array | `diff[l] += v`, `diff[r+1] -= v`, then prefix pass | many range updates, one read |

## Pitfalls
- Off-by-one: the prefix array has length n+1, and the range is `pre[r+1] - pre[l]`.
- Initialise the map with `0 → 1`, or subarrays starting at index 0 are missed.
- Negative numbers are fine for prefix sums, but not for two-pointer sliding windows.
- Use `long` when sums or products grow large.

## Recall
<details><summary>Answer</summary>

Why initialise the map with `0 → 1` when counting subarrays with sum k? A subarray starting at index 0 has a running total equal to k with an empty prefix of sum 0, so the empty prefix must be in the map.
</details>
