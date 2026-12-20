# 06 Quick Sort
Status: `new`
Tags: sorting, divide and conquer
Group: Search and sorting
Book ref: ch. 3.1 (sorting), 3.2 (library sort)

## Objectives
- **Objective 1: sort in place** with O(n log n) average time and O(log n) extra space.
- **Objective 2: partition around a pivot**, with a three-way partition for many equal keys.
- **Objective 3: select without a full sort** by recursing into one side only (quickselect, page 08).

| # | Problem | Objective |
|---|---|---|
| 1 | Sort an Array (912) | 1 |
| 2 | Sort Colors (75) | 2 |
| 3 | Kth Largest Element in an Array (215) | 3 |

## Idea
Pick a pivot value. Move every smaller value to its left and every larger value to its right, so the pivot lands in its final position. Then sort each side independently. Random pivots make the bad cases rare.

## Real-life usage
- Sorting arrays in memory where speed matters and stability does not: Java's `Arrays.sort` on primitives uses a dual-pivot variant of this idea.
- Splitting data around a threshold, such as partitioning orders into "large" and "small" before further processing.
- Finding the median or a top-K cutoff quickly (with quickselect).
- Sorting colour or category labels in place, using a three-way partition.

## Why it works
After one partition, the pivot is in its final sorted position, and nothing on the left can be greater than anything on the right. So the two sides are independent sub-problems. A balanced split gives log n levels of linear work. A random pivot makes a badly unbalanced split unlikely on any input.

## Limits
- Worst case O(n²) when every pivot is the smallest or largest value. Random pivots make this improbable, not impossible.
- Not stable: equal keys can change order.
- Recursion depth can be large in bad cases. Recurse into the smaller side first, or iterate.

## Complexity
| Item | Cost |
|---|---|
| Time | O(n log n) average, O(n²) worst |
| Space | O(log n) recursion (expected) |
| Stable | no |

## Implementation
```java
import java.util.Random;

static final Random RNG = new Random();

static void quickSort(int[] a, int lo, int hi) {          // inclusive bounds
    while (lo < hi) {
        int p = partition(a, lo, hi);
        // recurse into the smaller side, loop on the larger: bounded stack depth
        if (p - lo < hi - p) {
            quickSort(a, lo, p - 1);
            lo = p + 1;
        } else {
            quickSort(a, p + 1, hi);
            hi = p - 1;
        }
    }
}

// Lomuto partition with a random pivot. Returns the pivot's final index.
static int partition(int[] a, int lo, int hi) {
    int r = lo + RNG.nextInt(hi - lo + 1);
    swap(a, r, hi);
    int pivot = a[hi], i = lo;
    for (int j = lo; j < hi; j++) {
        if (a[j] < pivot) swap(a, i++, j);
    }
    swap(a, i, hi);
    return i;
}

static void swap(int[] a, int i, int j) { int t = a[i]; a[i] = a[j]; a[j] = t; }
```

## Variants
| Variant | Change | When to use |
|---|---|---|
| Three-way partition | split into `< pivot`, `= pivot`, `> pivot` | many duplicate keys |
| Hoare partition | two pointers from both ends | fewer swaps on average |
| Median-of-three pivot | pick the median of first, middle, last | a cheap guard against sorted input |
| Iterative | explicit stack | very deep recursion risk |

## Pitfalls
- A fixed pivot on sorted input gives O(n²). Randomise the pivot.
- Lomuto with many equal keys degrades. Use three-way partition.
- Java's `Arrays.sort(Object[])` is a stable merge sort. Use it when stability matters.

## Recall
<details><summary>Answer</summary>

Why does a random pivot protect against sorted input? A fixed pivot on sorted input always splits off one element, giving n levels. A random pivot is almost always near the middle, so the depth stays logarithmic.
</details>
