# 01 Two Pointers
Status: `new`

## Objectives
- **Objective 1: find a pair or tuple** in sorted data that meets a sum or value condition.
- **Objective 2: rearrange in place**: compact, partition, or deduplicate with a read and a write pointer.
- **Objective 3: compare from both ends**: palindrome and symmetry checks.
- **Objective 4: merge two sorted sequences** in one pass.

```
Two pointers
├── Obj 1: pair / tuple search   → L and R move toward each other on sorted data
├── Obj 2: in-place rewrite      → slow (write) pointer, fast (read) pointer
├── Obj 3: palindrome / symmetry → compare a[l] with a[r], move inward
└── Obj 4: merge sorted inputs   → advance the smaller head
```

| # | Problem | Objective |
|---|---|---|
| 1 | Two Sum II, Input Array Is Sorted (167) | 1 |
| 2 | 3Sum (15) | 1 |
| 3 | Container With Most Water (11) | 1 |
| 4 | Remove Duplicates from Sorted Array (26) | 2 |
| 5 | Valid Palindrome (125) | 3 |
| 6 | Merge Sorted Array (88) | 4 |

## Triggers
- Sorted array, find pair/triplet with target sum → two pointers
- Remove duplicates in place, partition, palindrome check → two pointers
- Merge two sorted sequences → two pointers

## Visual
```
sorted: [1, 2, 4, 7, 11, 15]   target = 15
         L                  R
sum = 1+15 = 16 > 15 → R--
         L              R
sum = 1+11 = 12 < 15 → L++
            L           R
sum = 2+11 = 13 < 15 → L++
               L        R
sum = 4+11 = 15 → found
```

## Java template
```java
int l = 0, r = a.length - 1;
while (l < r) {
    int s = a[l] + a[r];
    if (s == target) return new int[]{l, r};
    if (s < target) l++; else r--;
}
return new int[0];
```

## Complexity
Time O(n), space O(1). Sorting first adds O(n log n) if the input is unsorted.

## Pitfalls
- Requires sorted input (or a property that makes moving a pointer safe).
- Use `long` for the sum when values are large.
- Check `l < r` vs `l <= r` for the problem: pairs need distinct indices.

## Recall
<details><summary>Answer</summary>

Why move the left pointer up when the sum is too small? Because the array is sorted, increasing the left index is the only way to increase the sum without decreasing the right value.
</details>
