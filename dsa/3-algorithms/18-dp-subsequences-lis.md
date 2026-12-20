# 18 DP: Subsequences, LIS, LCS, Edit Distance
Status: `new`
Tags: DP, string, LIS
Group: Dynamic programming
Book ref: ch. 7.2, 7.5, 26 (for string structure)

## Objectives
- **Objective 1: longest increasing subsequence** length, in O(n log n) with tails.
- **Objective 2: longest common subsequence** length, with reconstruction through the table.
- **Objective 3: longest palindromic subsequence**: interval DP over `[i..j]`.
- **Objective 4: count distinct subsequences** that form a target string.

| # | Problem | Objective |
|---|---|---|
| 1 | Longest Increasing Subsequence (300) | 1 |
| 2 | Russian Doll Envelopes (354) | 1 |
| 3 | Longest Common Subsequence (1143) | 2 |
| 4 | Longest Palindromic Subsequence (516) | 3 |
| 5 | Distinct Subsequences (115) | 4 |

## Idea
A subsequence keeps the order of its elements but can skip others. For LIS, keep for each length the smallest tail value that achieves it; a binary search places each new element. For LCS and edit distance, a table compares prefixes, and each cell records the best value from the three ways the last characters could be handled.

## Real-life usage
- Ranking: the longest run of items that improve in order (for example, a sequence of improving scores).
- Version control: LCS powers line-by-line diffs.
- Spelling and search: edit distance ranks suggestions by similarity.
- Bioinformatics: LCS as a measure of shared structure between two sequences.

## Why it works
For LIS, keeping the smallest possible tail for each length is safe: a smaller tail can extend at least as many future elements. For LCS, the last characters either match (extend the best answer for both prefixes minus those characters) or they do not (drop one and keep the better of the two). Each case covers every possibility.

## Limits
- The LIS tails array does not hold a valid subsequence. Reconstruct separately if you need the elements.
- LCS and edit distance are O(m · n) in time and space; long strings need a different method.
- Counting distinct subsequences can overflow; use modular arithmetic when required.

## Complexity
| Problem | Time | Space |
|---|---|---|
| LIS (tails) | O(n log n) | O(n) |
| LCS | O(m · n) | O(m · n), or O(n) rolling |
| Edit distance | O(m · n) | O(m · n), or O(n) rolling |

## Implementation
```java
// LIS, O(n log n): tails[k] = smallest tail of an increasing subsequence of length k+1
static int lengthOfLis(int[] nums) {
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
}

// LCS: length of the longest common subsequence
static int lcs(String a, String b) {
    int m = a.length(), n = b.length();
    int[][] dp = new int[m + 1][n + 1];
    for (int i = 1; i <= m; i++)
        for (int j = 1; j <= n; j++)
            dp[i][j] = a.charAt(i - 1) == b.charAt(j - 1)
                ? dp[i - 1][j - 1] + 1
                : Math.max(dp[i - 1][j], dp[i][j - 1]);
    return dp[m][n];
}
```

## Variants
| Variant | Change | When to use |
|---|---|---|
| LIS reconstruction | store predecessor per element | need the actual sequence |
| Non-strict increase | use `tails[mid] <= x` | equal values allowed |
| Longest palindromic subsequence | interval DP with `s[i] == s[j]` rule | palindromes that skip characters |
| Distinct subsequences | `dp[i][j]` counts ways to build a prefix of t | counting, not optimising |
| Russian doll envelopes | sort one dimension, LIS on the other | two-dimensional nesting |

## Pitfalls
- Strict versus non-strict: `tails[mid] < x` means strictly increasing.
- For LCS reconstruction, walk back through the table from `dp[m][n]`.
- Distinct subsequences counts distinct values, not positions. Skipping repeated characters is needed to avoid double counting.

## Recall
<details><summary>Answer</summary>

What does `tails[k]` store in the O(n log n) LIS? The smallest possible tail value of any increasing subsequence of length k+1.
</details>
