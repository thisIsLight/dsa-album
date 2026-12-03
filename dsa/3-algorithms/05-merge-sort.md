# 05 Merge Sort
Status: `new`

## Objectives
- **Objective 1: sort stably** in guaranteed O(n log n) time.
- **Objective 2: count pairs during merge**: inversions, or pairs satisfying a cross-half condition.
- **Objective 3: sort a linked list** without random access, by splitting and merging nodes.
- **Objective 4: count per element** what lies to its right or left (merge sort with index tracking).

```
Merge sort
├── Obj 1: stable sort            → merge with <= on ties
├── Obj 2: count cross pairs      → when a[j] is taken first, add (mid − i)
├── Obj 3: linked list sort       → find middle with slow/fast, merge node lists
└── Obj 4: per-element counts     → sort (value, index) pairs, accumulate counts
```

| # | Problem | Objective |
|---|---|---|
| 1 | Sort an Array (912) | 1 |
| 2 | Sort List (148) | 3 |
| 3 | Reverse Pairs (493) | 2 |
| 4 | Count of Smaller Numbers After Self (315) | 4 |

## Triggers
- Stable O(n log n) sort needed, or counting inversions → merge sort
- Sorting linked lists → merge sort (no random access needed)
- Divide and conquer with a merge step → merge sort

## Visual
```
divide:  [5 2 4 1] → [5 2] [4 1] → [5] [2] [4] [1]
merge:   [2 5] [1 4] → [1 2 4 5]

levels: log n, each level O(n) work
```

## Java template
```java
void mergeSort(int[] a, int[] tmp, int lo, int hi) {   // [lo, hi)
    if (hi - lo < 2) return;
    int mid = lo + (hi - lo) / 2;
    mergeSort(a, tmp, lo, mid);
    mergeSort(a, tmp, mid, hi);
    int i = lo, j = mid, k = lo;
    while (i < mid && j < hi) tmp[k++] = a[i] <= a[j] ? a[i++] : a[j++];
    while (i < mid) tmp[k++] = a[i++];
    while (j < hi) tmp[k++] = a[j++];
    System.arraycopy(tmp, lo, a, lo, hi - lo);
}
```

## Complexity
Time O(n log n) all cases. Space O(n) for the temp array. Stable.

## Pitfalls
- Using `<` instead of `<=` in the merge breaks stability.
- Allocating a new temp array per call is slow; allocate once.
- Counting inversions: when `a[j]` is taken before `a[i]`, add `mid - i` inversions.

## Recall
<details><summary>Answer</summary>

Why is merge sort stable with `<=` in the merge step? Equal elements take from the left half first, so their original order is preserved.
</details>
