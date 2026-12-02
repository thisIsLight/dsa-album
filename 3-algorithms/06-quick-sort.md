# 06 Quick Sort
Status: `new`

## Objectives
- **Objective 1: sort in place** with O(n log n) average time and O(log n) extra space.
- **Objective 2: partition around a pivot**, including a three-way partition for many equal keys.
- **Objective 3: select without full sort** by recursing into one side only (quickselect, page 08).

```
Quick sort
├── Obj 1: in-place sort          → partition, recurse both sides, randomized pivot
├── Obj 2: partition              → Lomuto (one pass) or 3-way (lt / eq / gt)
└── Obj 3: selection              → recurse into the side containing k  → see page 08
```

| # | Problem | Objective |
|---|---|---|
| 1 | Sort an Array (912) | 1 |
| 2 | Sort Colors (75) | 2 |
| 3 | Kth Largest Element in an Array (215) | 3 |

## Triggers
- In-place average O(n log n) sort, cache-friendly → quick sort
- Partitioning around a pivot (also used by quickselect)

## Visual
```
pivot = 4 (last element)
[3 1 2 | 4 | 7 5 6]   partition: smaller left, larger right
recurse on [3 1 2] and [7 5 6]
```

## Java template
```java
void quickSort(int[] a, int lo, int hi) {           // inclusive
    if (lo >= hi) return;
    int p = partition(a, lo, hi);
    quickSort(a, lo, p - 1);
    quickSort(a, p + 1, hi);
}
int partition(int[] a, int lo, int hi) {
    // shuffle pivot to avoid worst case on sorted input
    int r = lo + new java.util.Random().nextInt(hi - lo + 1);
    int t = a[r]; a[r] = a[hi]; a[hi] = t;
    int pivot = a[hi], i = lo;
    for (int j = lo; j < hi; j++) {
        if (a[j] < pivot) { int s = a[i]; a[i] = a[j]; a[j] = s; i++; }
    }
    int s = a[i]; a[i] = a[hi]; a[hi] = s;
    return i;
}
```

## Complexity
Average O(n log n); worst O(n²) (bad pivots). Space O(log n) recursion. Not stable.

## Pitfalls
- Sorted or reverse-sorted input with a fixed pivot gives O(n²). Randomize the pivot.
- Deep recursion on degenerate input: recurse into the smaller side first, or iterate.
- Java's `Arrays.sort(int[])` already uses dual-pivot quicksort; you rarely write this in an interview unless asked.

## Recall
<details><summary>Answer</summary>

What input makes naive quick sort O(n²), and how do you avoid it? Already sorted input with the last element as pivot. Randomize the pivot.
</details>
