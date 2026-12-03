# 03 Prefix Sum
Status: `new`

## Objectives
- **Objective 1: answer range-sum queries** in O(1) after O(n) preprocessing.
- **Objective 2: count subarrays with a target sum** by pairing prefix sums with a hash map.
- **Objective 3: apply many range updates** using a difference array, then recover values with one prefix pass.
- **Objective 4: use prefix and suffix products** when division is not allowed or zeros exist.

```
Prefix sum
├── Obj 1: static range query     → pre[r+1] − pre[l]
├── Obj 2: count subarrays = k    → count of earlier prefixes equal to pre − k
├── Obj 3: many range updates     → diff[l] += v, diff[r+1] −= v, then prefix-sum diff
└── Obj 4: product except self    → prefix product × suffix product
```

| # | Problem | Objective |
|---|---|---|
| 1 | Range Sum Query, Immutable (303) | 1 |
| 2 | Subarray Sum Equals K (560) | 2 |
| 3 | Corporate Flight Bookings (1109) | 3 |
| 4 | Product of Array Except Self (238) | 4 |

## Triggers
- Many range-sum queries on a static array → prefix sum
- Count subarrays with sum k → prefix sum + HashMap
- Difference array for many range updates → prefix sum (reverse)

## Visual
```
a:      [3, 1, 4, 1, 5]
prefix: [0, 3, 4, 8, 9, 14]     prefix[i] = sum of a[0..i-1]

sum(l..r) = prefix[r+1] - prefix[l]
sum(1..3) = prefix[4] - prefix[1] = 9 - 3 = 6   (1+4+1)
```

## Java template
```java
long[] pre = new long[n + 1];
for (int i = 0; i < n; i++) pre[i + 1] = pre[i] + a[i];
long rangeSum = pre[r + 1] - pre[l];   // inclusive [l, r]

// Count subarrays with sum == k
Map<Long, Integer> seen = new HashMap<>();
seen.put(0L, 1);
long run = 0; int count = 0;
for (int x : a) {
    run += x;
    count += seen.getOrDefault(run - k, 0);
    seen.merge(run, 1, Integer::sum);
}
```

## Complexity
Build O(n), each query O(1). Subarray-count with HashMap: O(n) time, O(n) space.

## Pitfalls
- Off-by-one: prefix array has length n+1.
- Negative numbers break two-pointer tricks but not prefix sums; prefix + HashMap handles them.
- Initialize `seen` with `0 → 1`, or subarrays starting at index 0 are missed.

## Recall
<details><summary>Answer</summary>

Why initialize the map with `0 → 1` when counting subarrays with sum k? So subarrays that start at index 0 (running sum equals k) are counted.
</details>
