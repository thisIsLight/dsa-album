# 10 Z-algorithm
Status: `new`
Tags: string, search, pattern matching
Group: Strings
Book ref: ch. 26.4
Java tool: [String](../1-java-toolkit/02-string.md), [KMP](09-string-algorithms.md)

## Objectives
- **Objective 1: compute the Z-array** of a string in linear time: for each position, how far the string matches its own beginning.
- **Objective 2: find every occurrence of a pattern** in a text, by building `pattern + separator + text`.
- **Objective 3: measure repetition** in a string, such as the period or the longest prefix that repeats.

| # | Problem | Objective |
|---|---|---|
| 1 | Find the Index of the First Occurrence in a String (28), Z version | 2 |
| 2 | Repeated Substring Pattern (459) | 3 |
| 3 | Longest Happy Prefix (1392) | 3 |
| 4 | Count Occurrences of a pattern in a text (drill) | 2 |

## Idea
The Z-array `z[i]` is the length of the longest substring starting at `i` that equals a prefix of the string. While scanning, keep the rightmost window `[l, r)` already known to match a prefix. Inside that window, `z[i]` can be copied from the mirror position `i - l`, and only the part beyond `r` needs fresh comparisons.

## Real-life usage
- Text search with a known pattern, such as finding a word in a log file.
- Detecting repeated structure: a string is periodic when its Z-array has a long run of matches.
- Autocomplete and prefix matching in a stream of logs.
- Genome analysis: locating a motif in a sequence.

## Why it works
Inside the window `[l, r)`, the string matches its prefix, so the characters there mirror the prefix. A position `i` inside the window therefore starts with the same match length as its mirror `i - l`, capped by how far the window reaches. Every character comparison either extends the window to the right or stops early, and the window only moves right, so the total comparisons are linear.

## Limits
- Exact matching only. Approximate matches need a different method.
- The separator used to join pattern and text must not appear in either string.
- Memory is O(n + m) for the joined string. For very large texts, KMP uses less memory (page 26).

## Complexity
| Item | Cost |
|---|---|
| Z-array | O(n) time, O(n) space |
| Pattern search | O(n + m) time |

## Implementation
```java
// Z-array: z[i] = length of the longest common prefix of s and s[i..]
static int[] zFunction(String s) {
    int n = s.length();
    int[] z = new int[n];
    z[0] = n;
    for (int i = 1, l = 0, r = 0; i < n; i++) {
        if (i < r) z[i] = Math.min(r - i, z[i - l]);     // reuse the mirror value
        while (i + z[i] < n && s.charAt(z[i]) == s.charAt(i + z[i])) z[i]++;
        if (i + z[i] > r) { l = i; r = i + z[i]; }       // window moved further right
    }
    return z;
}

// All start indices where pattern occurs in text
static List<Integer> findAll(String pattern, String text) {
    String joined = pattern + '\u0001' + text;          // separator never occurs in the inputs
    int[] z = zFunction(joined);
    int m = pattern.length();
    List<Integer> hits = new ArrayList<>();
    for (int i = m + 1; i < joined.length(); i++) {
        if (z[i] >= m) hits.add(i - m - 1);
    }
    return hits;
}
```

## Variants
| Variant | Change | When to use |
|---|---|---|
| Period of a string | smallest `p` with `z[p] == n − p` and `p` dividing `n` | Repeated Substring Pattern |
| Longest happy prefix | largest `i` with `z[i] == n − i` | prefix that is also a suffix |
| Counting occurrences | count positions where `z[i] >= m` | counts instead of indices |
| KMP instead | prefix function (page 26) | same bounds, less memory |

## Pitfalls
- Forgetting the separator, so a match can run across the pattern and text boundary.
- Using a separator that appears in the input.
- Off-by-one in the mapping back from joined indices to text indices.

## Recall
<details><summary>Answer</summary>

Why is the Z-algorithm linear even though it compares characters inside the window? Characters inside the window are copied from the mirror position. Only comparisons past the right end of the window are new, and the right end never moves left.
</details>
