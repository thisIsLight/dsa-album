# 04 Binary Search
Status: `new`
Tags: search, binary search, sorted array
Group: Search and sorting
Book ref: ch. 3.3
Java tool: [Arrays.binarySearch](../1-java-toolkit/14-arrays-utility.md)

## Objectives
- **Objective 1: exact search** in a sorted array: find a value or report that it is absent.
- **Objective 2: boundary search**: first index with `a[i] ≥ x` (lower bound) or `a[i] > x` (upper bound).
- **Objective 3: search on the answer**: smallest or largest value for which a monotone check passes.
- **Objective 4: rotated or partially sorted arrays**: one half is always sorted, so test the target inside it.

| # | Problem | Objective |
|---|---|---|
| 1 | Binary Search (704) | 1 |
| 2 | Find First and Last Position of Element in Sorted Array (34) | 2 |
| 3 | Koko Eating Bananas (875) | 3 |
| 4 | Split Array Largest Sum (410) | 3 |
| 5 | Search in Rotated Sorted Array (33) | 4 |

## Idea
Keep an interval that is guaranteed to contain the answer. Test the middle element and throw away the half that cannot contain the answer. Each step halves the interval, so the search takes about log₂ n steps. For search on the answer, the test is a feasibility check instead of a comparison, and the check must be monotone: once true, it stays true.

## Real-life usage
- Looking up a word in a sorted index or dictionary.
- Finding the first version of a file that failed, when tests are monotone over commits (bisect).
- Capacity planning: the smallest server count that meets a latency target.
- Scheduling: the smallest speed at which a set of jobs finishes within a deadline.

## Why it works
If the middle element is too small for a lower bound, every element at or before it is also too small, so the left half can be discarded. For the answer search, a monotone predicate splits the range into a false part and a true part, and the test tells which part the boundary lies in. Each test removes half the remaining range.

## Limits
- Needs sorted data, or a monotone predicate. A check that is true for some values and false for others in no clear pattern cannot be searched.
- The range must be known. For unbounded searches, double the upper bound first (galloping).
- The check itself costs time. Total time is O(log range × check cost).

## Complexity
| Item | Cost |
|---|---|
| Search in sorted array | O(log n) |
| Search on the answer | O(log range × cost of check) |
| Space | O(1) |

## Implementation
```java
// Lower bound: first index with a[i] >= x (n if none)
static int lowerBound(int[] a, int x) {
    int lo = 0, hi = a.length;
    while (lo < hi) {
        int mid = lo + (hi - lo) / 2;        // avoids overflow of lo + hi
        if (a[mid] >= x) hi = mid; else lo = mid + 1;
    }
    return lo;
}

// Upper bound: first index with a[i] > x (n if none)
static int upperBound(int[] a, int x) {
    int lo = 0, hi = a.length;
    while (lo < hi) {
        int mid = lo + (hi - lo) / 2;
        if (a[mid] > x) hi = mid; else lo = mid + 1;
    }
    return lo;
}

// Search on the answer: smallest v in [lo, hi] with feasible(v) true
static long smallestFeasible(long lo, long hi, java.util.function.LongPredicate feasible) {
    while (lo < hi) {
        long mid = lo + (hi - lo) / 2;
        if (feasible.test(mid)) hi = mid; else lo = mid + 1;
    }
    return lo;
}
```

## Variants
| Variant | Change | When to use |
|---|---|---|
| Exact match | check `a[mid] == x` and return | "is x present" |
| Upper bound | test `a[mid] > x` | count of values ≤ x |
| Largest feasible | test `feasible(mid)` and search right when true | maximum value that works |
| Rotated array | find the sorted half, then test the target range | Search in Rotated Sorted Array |
| Galloping | double the hi bound until feasible | range unknown in advance |

## Pitfalls
- Overflow: use `lo + (hi - lo) / 2`.
- Mixing half-open `[lo, hi)` and closed `[lo, hi]` intervals causes infinite loops. Pick one and keep it.
- Lower and upper bound differ only in `>=` versus `>`.
- Search on the answer: make sure the predicate really is monotone before you rely on it.

## Recall
<details><summary>Answer</summary>

Which change turns the lower bound into the upper bound? Replace `a[mid] >= x` with `a[mid] > x`.
</details>
