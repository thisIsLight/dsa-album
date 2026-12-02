# 04 Binary Search
Status: `new`
Java tool: [Arrays.binarySearch](../1-java-toolkit/14-arrays-utility.md)

## Objectives
- **Objective 1: exact search** in a sorted array: find a value or report absence.
- **Objective 2: boundary search**: first index with a[i] ≥ x (lower bound) or a[i] > x (upper bound).
- **Objective 3: search on the answer**: smallest or largest value for which a monotonic check passes.
- **Objective 4: search in a rotated or partially sorted array**: one half is always sorted.

```
Binary search
├── Obj 1: exact match          → mid equals target
├── Obj 2: boundary             → lo < hi, test a[mid] ≥ x  (or > x)
├── Obj 3: on the answer        → feasible(mid) decides which half to keep
└── Obj 4: rotated / partial    → find the sorted half, then test the target inside it
```

| # | Problem | Objective |
|---|---|---|
| 1 | Binary Search (704) | 1 |
| 2 | Find First and Last Position of Element in Sorted Array (34) | 2 |
| 3 | Koko Eating Bananas (875) | 3 |
| 4 | Split Array Largest Sum (410) | 3 |
| 5 | Search in Rotated Sorted Array (33) | 4 |

## Triggers
- Sorted data, find element → binary search
- First/last position, lower/upper bound → binary search
- "Minimum value such that condition holds" (monotonic) → binary search on answer

## Visual
```
Find first index where a[i] >= x   (lower bound)
a: [1, 2, 2, 2, 5, 7]   x = 2

lo=0 hi=6 mid=3 a[3]=2 >=2 → hi=3 (keep mid)
lo=0 hi=3 mid=1 a[1]=2 >=2 → hi=1
lo=0 hi=1 mid=0 a[0]=1 <2  → lo=1
lo=1 = hi=1 → answer 1
```

## Java template
```java
// Lower bound: first index with a[i] >= x (returns n if none)
int lo = 0, hi = a.length;
while (lo < hi) {
    int mid = lo + (hi - lo) / 2;
    if (a[mid] >= x) hi = mid; else lo = mid + 1;
}
return lo;

// Upper bound: first index with a[i] > x
// same loop, change the test to a[mid] > x

// Binary search on answer: smallest v with feasible(v) true
long lo2 = minPossible, hi2 = maxPossible;
while (lo2 < hi2) {
    long mid = lo2 + (hi2 - lo2) / 2;
    if (feasible(mid)) hi2 = mid; else lo2 = mid + 1;
}
return lo2;
```

## Complexity
Time O(log n) for search on sorted array; O(log(range) × check) for answer search. Space O(1).

## Pitfalls
- Overflow in mid: use `lo + (hi - lo) / 2`.
- Choose half-open `[lo, hi)` or closed `[lo, hi]` and keep it consistent; infinite loops come from mixing them.
- Lower vs upper bound: the only difference is `>=` vs `>` in the test.

## Recall
<details><summary>Answer</summary>

Which condition gives the upper bound (first index with a[i] > x)? Replace `a[mid] >= x` with `a[mid] > x`.
</details>
