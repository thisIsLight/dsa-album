# 26 String Algorithms: KMP, Z-function, Rolling Hash
Status: `new`

## Objectives
- **Objective 1: find every occurrence of a pattern** in a text in linear time (KMP).
- **Objective 2: analyse a string's own repetition**: longest proper prefix that is also a suffix, periods.
- **Objective 3: compare substrings quickly** with polynomial hashes.
- **Objective 4: find repeated substrings** of fixed length across a text.

```
String algorithms
├── Obj 1: pattern occurrences  → KMP: text pointer never moves back
├── Obj 2: prefix–suffix / period → lps[n−1]; period = n − lps[n−1] if it divides n
├── Obj 3: substring equality   → hash(l, r) equal → likely equal, verify if needed
└── Obj 4: repeated substrings  → sliding fixed window + hash set of seen hashes
```

| # | Problem | Objective |
|---|---|---|
| 1 | Find the Index of the First Occurrence in a String (28) | 1 |
| 2 | Repeated Substring Pattern (459) | 2 |
| 3 | Longest Happy Prefix (1392) | 2 |
| 4 | Repeated DNA Sequences (187) | 4 |

## Triggers
- Find pattern P in text T in O(n + m) → KMP
- Longest prefix that is also a suffix → KMP failure function
- Compare or find substrings fast, many queries → rolling hash

## Visual
```
KMP failure (lps) for "ababaca":
index:  0 1 2 3 4 5 6
pattern a b a b a c a
lps:    0 0 1 2 3 0 1

lps[i] = length of longest proper prefix of p[0..i] that is also a suffix.
On mismatch, fall back to lps[j-1] instead of restarting.
```

## Java template
```java
// KMP failure function
int[] lps(String p) {
    int[] f = new int[p.length()];
    for (int i = 1, k = 0; i < p.length(); i++) {
        while (k > 0 && p.charAt(i) != p.charAt(k)) k = f[k - 1];
        if (p.charAt(i) == p.charAt(k)) k++;
        f[i] = k;
    }
    return f;
}

// Rolling hash (polynomial, mod a prime)
static final long M = 1_000_000_007L, B = 131;
long[] pre = new long[s.length() + 1], pw = new long[s.length() + 1];
pw[0] = 1;
for (int i = 0; i < s.length(); i++) {
    pre[i + 1] = (pre[i] * B + s.charAt(i)) % M;
    pw[i + 1] = pw[i] * B % M;
}
// hash of s[l..r) = (pre[r] - pre[l] * pw[r-l]) mod M
long sub(int l, int r) { return ((pre[r] - pre[l] * pw[r - l]) % M + M) % M; }
```

## Complexity
KMP O(n + m) time, O(m) space. Rolling hash: O(n) preprocessing, O(1) per substring hash comparison (probabilistic).

## Pitfalls
- KMP: on mismatch with k > 0, fall back with `k = f[k-1]`, do not reset to 0.
- Rolling hash collisions: use a second modulus or random base for safety.
- `pre[l] * pw[r-l]` can overflow if not reduced; keep values modded.

## Recall
<details><summary>Answer</summary>

What does KMP do on a mismatch after matching k characters? Falls back to `lps[k-1]` and continues, so it never re-reads text characters.
</details>
