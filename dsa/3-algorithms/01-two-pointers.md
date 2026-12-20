# 01 Two Pointers
Status: `new`
Tags: search, two pointers, array
Group: Search and sorting
Book ref: ch. 8.1
Java tool: [Arrays](../1-java-toolkit/14-arrays-utility.md)

## Objectives
- **Objective 1: find a pair or triplet** in sorted data that meets a sum condition.
- **Objective 2: rewrite in place**: compact, partition, or deduplicate with a read and a write pointer.
- **Objective 3: compare from both ends**: palindrome and symmetry checks.
- **Objective 4: merge two sorted sequences** in one pass.

| # | Problem | Objective |
|---|---|---|
| 1 | Two Sum II, Input Array Is Sorted (167) | 1 |
| 2 | 3Sum (15) | 1 |
| 3 | Container With Most Water (11) | 1 |
| 4 | Remove Duplicates from Sorted Array (26) | 2 |
| 5 | Valid Palindrome (125) | 3 |
| 6 | Merge Sorted Array (88) | 4 |

## Idea
Keep two indices that move in one direction each, so one pass over the data covers every useful pair. In sorted data, moving the left index up only increases the sum, and moving the right index down only decreases it. So each step rules out a whole set of pairs safely.

## Real-life usage
- Matching two sorted lists of timestamps, such as finding two events that are exactly one hour apart in a sorted log.
- Merging two sorted files or streams into one ordered output.
- Checking whether a word or DNA read is a palindrome.
- Compacting a sorted record list in place, removing duplicates without extra memory.

## Why it works
Take the sum at the two ends. If it is too small, the left value is too small to pair with the right value or any value to its right, because the array is sorted. So the left index can move up safely. The same argument moves the right index down when the sum is too large. Each index moves at most n times, so the pass is O(n).

## Limits
- Needs sorted input, or a property that lets a pointer move safely. Sorting first costs O(n log n).
- Works for pair-style conditions. Counting all subarrays with a sum needs prefix sums (page 03).
- For "pairs with a sum in an unsorted array", use a hash set instead (see the Hash table page in the data-structures section).

## Complexity
| Item | Cost |
|---|---|
| Time | O(n) after sorting (O(n log n) with the sort) |
| Space | O(1) |

## Implementation
```java
// Two Sum on a sorted array: return indices of a pair summing to target, or null
static int[] twoSumSorted(int[] a, int target) {
    int l = 0, r = a.length - 1;
    while (l < r) {
        long s = (long) a[l] + a[r];          // long avoids overflow
        if (s == target) return new int[]{l, r};
        if (s < target) l++; else r--;
    }
    return null;
}

// Remove duplicates in place, returns the new length
static int removeDuplicates(int[] a) {
    if (a.length == 0) return 0;
    int w = 1;                                 // write pointer
    for (int r = 1; r < a.length; r++) {       // read pointer
        if (a[r] != a[w - 1]) a[w++] = a[r];
    }
    return w;
}
```

## Variants
| Variant | Change | When to use |
|---|---|---|
| 3Sum | fix one index, run two pointers on the rest | triplets summing to zero |
| Container with most water | move the shorter side inward | maximise area between two lines |
| Palindrome check | compare `a[l]` with `a[r]`, move both inward | strings, with skipping non-letters |
| Merge two sorted arrays | advance the smaller head | merge sort step, merging logs |

## Pitfalls
- Sorted input is required. Check the problem statement.
- Use `long` for the sum when values are large.
- Distinct indices: `l < r`, not `l <= r`, for pairs.
- 3Sum needs duplicate skipping, or the same triplet appears more than once.

## Recall
<details><summary>Answer</summary>

Why is it safe to move the left pointer up when the sum is too small? In a sorted array, every value to the right of the left pointer is at least as large, so no pair using the current left value can reach the target.
</details>
