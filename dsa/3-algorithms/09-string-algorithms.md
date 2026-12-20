# 09 String Algorithms: KMP, Z-function, Rolling Hash
Status: `new`
Tags: string, search, hashing
Group: Strings
Book ref: ch. 26.1–26.4

## Objectives
- **Objective 1: find every occurrence of a pattern** in a text in linear time (KMP).
- **Objective 2: analyse a string's own repetition**: the longest prefix that is also a suffix, and periods.
- **Objective 3: compare substrings quickly** with polynomial hashes.
- **Objective 4: find repeated substrings** of a fixed length across a text.

| # | Problem | Objective |
|---|---|---|
| 1 | Find the Index of the First Occurrence in a String (28) | 1 |
| 2 | Repeated Substring Pattern (459) | 2 |
| 3 | Longest Happy Prefix (1392) | 2 |
| 4 | Repeated DNA Sequences (187) | 4 |

## Idea
KMP precomputes, for each prefix of the pattern, the length of its longest proper prefix that is also a suffix. On a mismatch, the search falls back to that length instead of restarting, so the text pointer never moves backward. Rolling hashes turn a substring into a number, so equal substrings give equal numbers in O(1) after preprocessing.

## Real-life usage
- Text editors and search: finding a word in a document.
- Intrusion detection: scanning traffic for known byte signatures.
- Plagiarism and duplicate detection: finding repeated passages with hashes.
- DNA analysis: repeated sequences and motif search.

## Why it works
The fallback table is correct because it records every way the pattern can overlap itself. After a mismatch at pattern position k, the longest border of the matched part is the next position that can still match, so no possible match is skipped. Rolling hashes work because the hash of a substring can be computed from prefix hashes, so comparing two substrings is comparing two numbers.

## Limits
- Hash comparisons can collide. A match is only likely, so verify when correctness matters, or use two moduli.
- KMP finds exact matches only. Approximate matching needs other methods.
- Repeated-substring searches store many hashes; memory is proportional to the number of windows.

## Complexity
| Algorithm | Time | Space |
|---|---|---|
| KMP | O(n + m) | O(m) |
| Rolling hash preprocessing | O(n) | O(n) |
| Hash comparison | O(1) | — |

## Implementation
```java
// KMP failure function: lps[i] = longest proper prefix of p[0..i] that is also a suffix
static int[] lps(String p) {
    int[] f = new int[p.length()];
    for (int i = 1, k = 0; i < p.length(); i++) {
        while (k > 0 && p.charAt(i) != p.charAt(k)) k = f[k - 1];
        if (p.charAt(i) == p.charAt(k)) k++;
        f[i] = k;
    }
    return f;
}

// All start indices where p occurs in s
static List<Integer> kmpSearch(String s, String p) {
    int[] f = lps(p);
    List<Integer> hits = new ArrayList<>();
    for (int i = 0, k = 0; i < s.length(); i++) {
        while (k > 0 && s.charAt(i) != p.charAt(k)) k = f[k - 1];
        if (s.charAt(i) == p.charAt(k)) k++;
        if (k == p.length()) {
            hits.add(i - p.length() + 1);
            k = f[k - 1];
        }
    }
    return hits;
}

// Polynomial rolling hash: hash of s[l..r) in O(1)
static final long M = 1_000_000_007L, B = 131;
static long[] pre, pw;
static void buildHash(String s) {
    int n = s.length();
    pre = new long[n + 1];
    pw = new long[n + 1];
    pw[0] = 1;
    for (int i = 0; i < n; i++) {
        pre[i + 1] = (pre[i] * B + s.charAt(i)) % M;
        pw[i + 1] = pw[i] * B % M;
    }
}
static long subHash(int l, int r) {
    return ((pre[r] - pre[l] * pw[r - l]) % M + M) % M;
}
```

## Variants
| Variant | Change | When to use |
|---|---|---|
| Z-algorithm | Z-array of `p + '#' + s` | alternative to KMP, same bounds |
| Double hashing | two moduli or random base | fewer collisions |
| Longest happy prefix | `lps` of the whole string | prefix that is also a suffix |
| Period of a string | `n − lps[n−1]` if it divides n | Repeated Substring Pattern |
| Repeated fixed-length substrings | sliding window hashes in a set | Repeated DNA Sequences |

## Pitfalls
- KMP: on a mismatch with k > 0, fall back with `k = f[k-1]`; do not reset to 0.
- Rolling hash collisions are possible. Verify matches when correctness matters.
- `pre[l] * pw[r − l]` can overflow without modding; keep values reduced.

## Recall
<details><summary>Answer</summary>

What does KMP do on a mismatch after matching k characters? It falls back to `lps[k−1]` and tries again from there. The text pointer never moves back.
</details>
