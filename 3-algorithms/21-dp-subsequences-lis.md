# 21 DP: Subsequences, LIS, LCS, Edit Distance
Status: `new`

## Objectives
- **Objective 1: longest increasing subsequence** length, in O(n log n) with tails.
- **Objective 2: longest common subsequence** length, with reconstruction through the table.
- **Objective 3: longest palindromic subsequence**: interval DP over [i..j].
- **Objective 4: count distinct subsequences** that form a target string.

```
Subsequence DP
├── Obj 1: LIS              → tails[] with lower-bound replacement
├── Obj 2: LCS              → dp[i][j], walk back to rebuild
├── Obj 3: palindromic      → s[i] == s[j] ? dp[i+1][j−1] + 2 : max(dp[i+1][j], dp[i][j−1])
└── Obj 4: distinct count   → dp[i][j] counts ways, dedupe with the last occurrence
```

| # | Problem | Objective |
|---|---|---|
| 1 | Longest Increasing Subsequence (300) | 1 |
| 2 | Russian Doll Envelopes (354) | 1 |
| 3 | Longest Common Subsequence (1143) | 2 |
| 4 | Longest Palindromic Subsequence (516) | 3 |
| 5 | Distinct Subsequences (115) | 4 |

## Triggers
- Longest increasing subsequence → LIS (O(n log n) with binary search)
- Common subsequence of two strings → LCS
- Transform one string into another → edit distance

## Visual
```
LCS("abcde", "ace")
     ""  a  c  e
""    0  0  0  0
a     0  1  1  1
b     0  1  1  1
c     0  1  2  2
d     0  1  2  2
e     0  1  2  3   → LCS = 3

LIS with tails (O(n log n)): tails[k] = smallest tail of an increasing subsequence of length k+1
```

## Java template
```java
// LCS
int[][] dp = new int[m + 1][n + 1];
for (int i = 1; i <= m; i++)
    for (int j = 1; j <= n; j++)
        dp[i][j] = a.charAt(i-1) == b.charAt(j-1)
            ? dp[i-1][j-1] + 1
            : Math.max(dp[i-1][j], dp[i][j-1]);

// LIS, O(n log n)
int[] tails = new int[nums.length];
int size = 0;
for (int x : nums) {
    int lo = 0, hi = size;
    while (lo < hi) {                       // lower bound in tails[0..size)
        int mid = lo + (hi - lo) / 2;
        if (tails[mid] < x) lo = mid + 1; else hi = mid;
    }
    tails[lo] = x;
    if (lo == size) size++;
}
return size;
```

## Complexity
LCS and edit distance: O(m·n) time and space. LIS: O(n log n) time, O(n) space.

## Pitfalls
- LIS `tails` array does not hold the actual subsequence; reconstruct separately if needed.
- Strict vs non-strict increase: use `tails[mid] < x` for strictly increasing.
- For LCS reconstruction, walk back through the table.

## Recall
<details><summary>Answer</summary>

What does `tails[k]` store in the O(n log n) LIS? The smallest possible tail value of any increasing subsequence of length k+1.
</details>
