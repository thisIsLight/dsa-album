# 05 Merge Sort
Status: `new`
Tags: sorting, divide and conquer
Group: Search and sorting
Book ref: ch. 3.1

## Objectives
- **Objective 1: sort stably in guaranteed O(n log n)** time.
- **Objective 2: count pairs during the merge**: inversions, or pairs that cross the midpoint and satisfy a condition.
- **Objective 3: sort a linked list** without random access.
- **Objective 4: per-element counts** such as "how many smaller values come after me".

| # | Problem | Objective |
|---|---|---|
| 1 | Sort an Array (912) | 1 |
| 2 | Sort List (148) | 3 |
| 3 | Reverse Pairs (493) | 2 |
| 4 | Count of Smaller Numbers After Self (315) | 4 |

## Idea
Split the array in half, sort each half recursively, then merge the two sorted halves in one pass. Splitting takes log n levels, and each level does linear merging work, so the total is O(n log n) in every case.

## Real-life usage
- Sorting large files that do not fit in memory: sort chunks, then merge them (external merge sort).
- Sorting records where equal keys must keep their original order, such as sorting a contact list by surname after sorting by first name.
- Counting how far items are out of order, such as measuring how unsorted a ranking is (inversion count).
- Merging sorted logs from several servers into one timeline.

## Why it works
Two sorted halves can be merged in linear time by always taking the smaller front element. Recursion reduces the problem until each piece has one element, which is trivially sorted. Each merge takes time proportional to its size, and the sizes at each level add up to n.

## Limits
- Needs O(n) extra space for the merge buffer (in-place merging is complicated).
- Slower in practice than quick sort on arrays in memory, because of copying.
- Recursion depth is only log n, so it is safe on large inputs.

## Complexity
| Item | Cost |
|---|---|
| Time | O(n log n) best, average, and worst |
| Space | O(n) buffer, O(log n) recursion |
| Stable | yes |

## Implementation
```java
// Merge sort on a[lo, hi), with a shared temporary buffer
static void mergeSort(int[] a, int[] tmp, int lo, int hi) {
    if (hi - lo < 2) return;
    int mid = lo + (hi - lo) / 2;
    mergeSort(a, tmp, lo, mid);
    mergeSort(a, tmp, mid, hi);
    int i = lo, j = mid, k = lo;
    while (i < mid && j < hi) tmp[k++] = a[i] <= a[j] ? a[i++] : a[j++];   // <= keeps stability
    while (i < mid) tmp[k++] = a[i++];
    while (j < hi) tmp[k++] = a[j++];
    System.arraycopy(tmp, lo, a, lo, hi - lo);
}

// Count inversions: pairs i < j with a[i] > a[j]
static long countInversions(int[] a, int[] tmp, int lo, int hi) {
    if (hi - lo < 2) return 0;
    int mid = lo + (hi - lo) / 2;
    long inv = countInversions(a, tmp, lo, mid) + countInversions(a, tmp, mid, hi);
    int i = lo, j = mid, k = lo;
    while (i < mid && j < hi) {
        if (a[i] <= a[j]) tmp[k++] = a[i++];
        else { inv += mid - i; tmp[k++] = a[j++]; }   // a[j] jumps over all remaining left items
    }
    while (i < mid) tmp[k++] = a[i++];
    while (j < hi) tmp[k++] = a[j++];
    System.arraycopy(tmp, lo, a, lo, hi - lo);
    return inv;
}
```

## Variants
| Variant | Change | When to use |
|---|---|---|
| Inversion count | add `mid − i` when a right item is taken first | how far a sequence is from sorted |
| Reverse pairs | count pairs with `a[i] > 2 × a[j]` before merging | pairs with a ratio condition |
| Linked list sort | find middle with slow/fast pointers, merge node lists | sorting a linked list without arrays |
| External merge sort | sort chunks, merge with a heap | data larger than memory |

## Pitfalls
- Using `<` in the merge instead of `<=` breaks stability.
- Allocating a new buffer per call is slow. Allocate one buffer.
- For inversions, count when the right element is taken first, not when the left one is.
- Use `long` for inversion counts. They can exceed `int`.

## Recall
<details><summary>Answer</summary>

Why is merge sort stable with `<=` in the merge? Equal elements take the left one first, so their original order is preserved.
</details>
