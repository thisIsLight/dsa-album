# 02 Sliding Window
Status: `new`
Tags: search, sliding window, string, array
Group: Search and sorting
Book ref: ch. 8.1 (two pointers), 8.3 (sliding window minimum)
Java tool: [HashMap](../1-java-toolkit/05-hashmap.md), [String](../1-java-toolkit/02-string.md)

## Objectives
- **Objective 1: longest qualifying window**: expand the right end, shrink the left until valid.
- **Objective 2: shortest qualifying window**: shrink while valid, record the length before each shrink.
- **Objective 3: count qualifying subarrays**: at most K, at least K, or exactly K.
- **Objective 4: fixed-size window**: slide a window of constant length and compare its contents.

| # | Problem | Objective |
|---|---|---|
| 1 | Longest Substring Without Repeating Characters (3) | 1 |
| 2 | Longest Repeating Character Replacement (424) | 1 |
| 3 | Permutation in String (567) | 4 |
| 4 | Number of Subarrays with At Least K Distinct Elements | 3 |
| 5 | Number of Subarrays with At Most K Distinct Elements | 3 |
| 6 | Number of Subarrays with Exactly K Distinct Elements (992) | 3 |

## Idea
A window is a contiguous range `[l, r]` that always satisfies (or fails) a rule. Move `r` forward one step at a time, adding the new element. Then move `l` forward only while the rule is broken (for maximum length) or while it still holds (for minimum length). Each element enters and leaves the window once, so the whole pass is linear.

## Real-life usage
- Network monitoring: the longest stretch of traffic where no more than K packets are errors.
- Text search: the shortest passage in a document that contains all search terms.
- Rate limits: the most requests in any time window that stay under a threshold.
- Sensor data: the longest run of readings within a safe range.

## Why it works
Expanding `r` only adds elements, and shrinking `l` only removes them. For maximum length, once the window is invalid, every longer window that starts at `l` is also invalid, so moving `l` is safe. For counting, the window ending at `r` that starts anywhere from `l` to `r` is valid, so it contributes `r - l + 1` subarrays at once.

**Exactly K.** A subarray with at most K distinct values either has exactly K or at most K−1. So `exactly(K) = atMost(K) − atMost(K−1)`. This avoids a separate exact-count window.

## Limits
- The rule must be monotone: adding elements can only make it worse (or only better), so shrinking has a clear meaning.
- Works on contiguous ranges only. Non-contiguous subsequences need DP.
- Counts can exceed `int`; use `long`.

## Complexity
| Item | Cost |
|---|---|
| Time | O(n) per pass (exactly K uses two passes) |
| Space | O(alphabet) for character counts, O(n) for a general map |

## Implementation
```java
// Longest substring without repeating characters
static int lengthOfLongestSubstring(String s) {
    Map<Character, Integer> last = new HashMap<>();
    int best = 0, l = 0;
    for (int r = 0; r < s.length(); r++) {
        char c = s.charAt(r);
        if (last.containsKey(c) && last.get(c) >= l) l = last.get(c) + 1;
        last.put(c, r);
        best = Math.max(best, r - l + 1);
    }
    return best;
}

// Longest repeating character replacement: window valid when length - maxFreq <= k
static int characterReplacement(String s, int k) {
    int[] cnt = new int[26];
    int l = 0, maxF = 0, best = 0;
    for (int r = 0; r < s.length(); r++) {
        maxF = Math.max(maxF, ++cnt[s.charAt(r) - 'A']);
        while ((r - l + 1) - maxF > k) cnt[s.charAt(l++) - 'A']--;
        best = Math.max(best, r - l + 1);
    }
    return best;
}

// Fixed-size window: is some permutation of s1 a substring of s2?
static boolean checkInclusion(String s1, String s2) {
    int m = s1.length();
    int[] need = new int[26], win = new int[26];
    for (char c : s1.toCharArray()) need[c - 'a']++;
    for (int r = 0; r < s2.length(); r++) {
        win[s2.charAt(r) - 'a']++;
        if (r >= m) win[s2.charAt(r - m) - 'a']--;
        if (r >= m - 1 && Arrays.equals(need, win)) return true;
    }
    return false;
}

// Count subarrays with at most k distinct values
static long atMost(int[] a, int k) {
    Map<Integer, Integer> cnt = new HashMap<>();
    long res = 0;
    int l = 0;
    for (int r = 0; r < a.length; r++) {
        cnt.merge(a[r], 1, Integer::sum);
        while (cnt.size() > k) {
            cnt.merge(a[l], -1, Integer::sum);
            if (cnt.get(a[l]) == 0) cnt.remove(a[l]);
            l++;
        }
        res += r - l + 1;
    }
    return res;
}

// Exactly k distinct values, and at least k
static long exactly(int[] a, int k) { return atMost(a, k) - atMost(a, k - 1); }
static long atLeast(int[] a, int k) {
    long n = a.length;
    return n * (n + 1) / 2 - atMost(a, k - 1);
}
```

## Variants
| Variant | Change | When to use |
|---|---|---|
| Max length | expand always, shrink while invalid, record after shrink | longest valid range |
| Min length | shrink while valid, record before each shrink | shortest valid range |
| Count at most K | add `r - l + 1` per right end | number of valid subarrays |
| Count exactly K | `atMost(K) - atMost(K-1)` | exact count without a second window |
| Fixed size | window length is constant, add one and remove one | anagram or permutation matching |

## Pitfalls
- Shrink with `while`, not `if`, when one step may not restore validity.
- Record the answer at the right moment: after shrinking for maximum length, before shrinking for minimum length.
- Stale map entries: check `last.get(c) >= l`, not only `containsKey`.
- `atMost(a, 0)` returns 0 for non-empty input, which makes `exactly(a, 1)` correct.
- Use `long` for counts.

## Recall
<details><summary>Answer</summary>

Why is "exactly K" computed as `atMost(K) − atMost(K−1)`? A subarray with at most K distinct values either has exactly K distinct values or at most K−1. Subtracting the second count leaves exactly the subarrays with K.
</details>
