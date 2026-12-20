# 11 String hashing
Status: `new`
Tags: string, search, hashing
Group: Strings
Book ref: ch. 26.3
Java tool: [String](../1-java-toolkit/02-string.md), [HashSet](../1-java-toolkit/06-hashset.md)

## Objectives
- **Objective 1: compare any two substrings in O(1)** after O(n) preprocessing.
- **Objective 2: find repeated substrings** of a fixed length by storing hashes in a set.
- **Objective 3: check palindromes quickly** by comparing a substring's hash with its reversed hash.

| # | Problem | Objective |
|---|---|---|
| 1 | Repeated DNA Sequences (187) | 2 |
| 2 | Longest Duplicate Substring (1044) | 1, 2 |
| 3 | Find All Anagrams in a String (438) | 1 |
| 4 | Count substrings that are palindromes (647), hash version | 3 |

## Idea
Give each string a number, its hash, computed as a polynomial in a base `B` modulo a prime `M`: the characters are the coefficients. Prefix hashes let you compute the hash of any substring with one subtraction and one multiplication. Equal substrings always have equal hashes. Different substrings can collide, so hashes are used to find likely matches and can be checked directly when correctness matters.

## Real-life usage
- Detecting duplicate or near-duplicate text in documents, such as plagiarism checks.
- Finding repeated sequences in logs, DNA, or network packets.
- Synchronising files: comparing chunks by hash to find which parts differ (rsync-style).
- Searching for a pattern in a text with the Rabin-Karp method.

## Why it works
The hash of `s[l..r)` is `(H[r] − H[l] · B^(r−l)) mod M`, where `H` holds prefix hashes. Subtracting the prefix removes everything before `l`, and the power shifts the rest into place. Two equal strings produce equal numbers, so a mismatch proves inequality. Equal numbers only suggest equality, because two different strings can share a hash. Using two independent moduli makes an accidental collision very unlikely.

## Limits
- Collisions are possible. A hash match is a candidate, not a proof, unless you verify it.
- The base and modulus must be chosen well. Fixed, public constants can be attacked with crafted inputs.
- Preprocessing is O(n) time and memory for the prefix and power arrays.

## Complexity
| Item | Cost |
|---|---|
| Preprocessing | O(n) |
| Substring hash | O(1) |
| Compare two substrings | O(1) with hashes (O(length) if you verify) |

## Implementation
```java
import java.util.Random;

// Double hash: two moduli and random bases, so accidental collisions are very unlikely
static final class StringHash {
    static final long M1 = 1_000_000_007L, M2 = 998_244_353L;
    private final long b1, b2;
    private final long[] h1, h2, p1, p2;

    StringHash(String s) {
        int n = s.length();
        Random rnd = new Random();
        b1 = 300 + rnd.nextInt(1_000_000);
        b2 = 300 + rnd.nextInt(1_000_000);
        h1 = new long[n + 1]; h2 = new long[n + 1];
        p1 = new long[n + 1]; p2 = new long[n + 1];
        p1[0] = 1; p2[0] = 1;
        for (int i = 0; i < n; i++) {
            h1[i + 1] = (h1[i] * b1 + s.charAt(i)) % M1;
            h2[i + 1] = (h2[i] * b2 + s.charAt(i)) % M2;
            p1[i + 1] = p1[i] * b1 % M1;
            p2[i + 1] = p2[i] * b2 % M2;
        }
    }

    // hash of s[l..r) as a pair packed into one long
    long get(int l, int r) {
        long a = ((h1[r] - h1[l] * p1[r - l]) % M1 + M1) % M1;
        long b = ((h2[r] - h2[l] * p2[r - l]) % M2 + M2) % M2;
        return a * M2 + b;
    }
}

// Repeated substrings of length k (returns distinct starting strings)
static Set<String> repeated(String s, int k) {
    StringHash sh = new StringHash(s);
    Set<Long> seen = new HashSet<>();
    Set<String> out = new HashSet<>();
    for (int i = 0; i + k <= s.length(); i++) {
        long h = sh.get(i, i + k);
        if (!seen.add(h)) out.add(s.substring(i, i + k));   // candidate; verify if needed
    }
    return out;
}
```

The packed key `a * M2 + b` fits in a `long` because both moduli are below 2³⁰. Verify a candidate with `equals` on the substring when a false positive would matter.

## Variants
| Variant | Change | When to use |
|---|---|---|
| Single modulus | one hash only | speed matters and collisions are acceptable |
| Palindrome check | compare forward hash with the hash of the reversed string | palindromic substrings |
| Rabin-Karp search | compare the pattern hash with each window hash | pattern search with many patterns |
| Longest duplicate | binary search on length, hashes at each length | longest repeated substring |

## Pitfalls
- Using one modulus with a fixed base. A crafted input can collide on purpose.
- Trusting a hash match without verification when correctness depends on it.
- Overflow: keep every product reduced modulo the prime before multiplying again.

## Recall
<details><summary>Answer</summary>

Why does `H[r] − H[l] · B^(r−l)` give the hash of just `s[l..r)`? The prefix hash `H[r]` includes everything up to `r`. Multiplying `H[l]` by `B^(r−l)` shifts it to the same weight as the part beyond `l`, so subtracting removes the prefix and keeps only the substring.
</details>
