# 02 Sliding Window
Status: `new`

## Objectives
Sliding window has two objectives. Both apply to a **contiguous** subarray or substring.

- **Objective 1: length of a qualifying window.** Maximum length satisfying a condition, or minimum length satisfying a condition.
- **Objective 2: count of qualifying subarrays.** At least K, at most K, or exactly K.

## Visual
```
Sliding window
├── Objective 1: window LENGTH
│   ├── maximum length  → expand always, shrink while INVALID
│   └── minimum length  → expand always, shrink while VALID
└── Objective 2: subarray COUNT
    ├── at most K    → add (r − l + 1) for each r
    ├── at least K   → total − AtMost(K − 1)
    └── exactly K    → AtMost(K) − AtMost(K − 1)
```

```
Exactly(K) = AtMost(K) − AtMost(K − 1)

all subarrays with ≤ K distinct   = [ exactly K ] + [ ≤ K−1 distinct ]
so exactly K = AtMost(K) − AtMost(K−1)
```

## Recognition
- "Longest / shortest / maximum / minimum" + contiguous → Objective 1.
- "Number of subarrays" + "at least / at most / exactly K" → Objective 2.
- Exactly K is never counted directly. Compute AtMost twice and subtract.

## Question bank
| # | Problem | Objective |
|---|---|---|
| 1 | Longest Substring Without Repeating Characters | Max length |
| 2 | Longest Repeating Character Replacement | Max length |
| 3 | Permutation in String (Check Inclusion) | Fixed window, match |
| 4 | Number of Subarrays with At Least K Distinct Elements | Count, at least |
| 5 | Number of Subarrays with At Most K Distinct Elements | Count, at most |
| 6 | Number of Subarrays with Exactly K Distinct Elements | Count, exactly |

## Java template: maximum length
Expand `r` every step. Shrink `l` while the window is invalid. Record the best length after shrinking.
```java
int l = 0, best = 0;
for (int r = 0; r < n; r++) {
    add(s[r]);
    while (invalid()) { remove(s[l]); l++; }
    best = Math.max(best, r - l + 1);
}
return best;
```

Problem 1, with a last-seen index map:
```java
Map<Character, Integer> last = new HashMap<>();
int best = 0, l = 0;
for (int r = 0; r < s.length(); r++) {
    char c = s.charAt(r);
    if (last.containsKey(c) && last.get(c) >= l) l = last.get(c) + 1;
    last.put(c, r);
    best = Math.max(best, r - l + 1);
}
return best;
```

Problem 2: window is valid while `windowLength − maxFrequency ≤ k`.
```java
int[] cnt = new int[26];
int l = 0, maxF = 0, best = 0;
for (int r = 0; r < s.length(); r++) {
    maxF = Math.max(maxF, ++cnt[s.charAt(r) - 'A']);
    while ((r - l + 1) - maxF > k) cnt[s.charAt(l++) - 'A']--;
    best = Math.max(best, r - l + 1);
}
return best;
```

## Java template: minimum length
Expand `r` every step. While the window is valid, record its length and shrink `l`.
```java
int l = 0, best = Integer.MAX_VALUE;
for (int r = 0; r < n; r++) {
    add(s[r]);
    while (valid()) {
        best = Math.min(best, r - l + 1);
        remove(s[l]); l++;
    }
}
return best == Integer.MAX_VALUE ? 0 : best;
```

## Java template: fixed-size window (Problem 3)
The window length is fixed at `|s1|`. Slide it and compare frequency arrays.
```java
boolean checkInclusion(String s1, String s2) {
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
```

## Java template: count subarrays with at most K distinct (Problem 5)
For each right end `r`, every start from `l` to `r` is valid. Add `r − l + 1`.
```java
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
```

## Count formulas
- **At most K:** `atMost(a, K)`, computed directly.
- **At least K (Problem 4):** `total − atMost(a, K − 1)`, where `total = n(n+1)/2`.
- **Exactly K (Problem 6):** `atMost(a, K) − atMost(a, K − 1)`.

```java
long exactly = atMost(a, k) - atMost(a, k - 1);
long atLeast = (long) n * (n + 1) / 2 - atMost(a, k - 1);
```

## Complexity
Each index enters and leaves the window at most once, so each pass is O(n). Exactly K runs two passes, still O(n). Space is O(alphabet) for character counts, or O(n) for a general map.

## Pitfalls
- Shrink with `while`, not `if`, when one step may not restore validity.
- Record the answer at the right moment: after shrinking for maximum length, before shrinking for minimum length.
- In Problem 2, `maxF` is never decreased. This is correct: the window only grows when a new maximum appears, so a stale maximum never lets an invalid window survive.
- Stale map entries: check `last.get(c) >= l`, not only `containsKey`.
- `atMost(a, 0)` returns 0 for non-empty input, so `exactly(a, 1)` correctly reduces to `atMost(a, 1)`.
- Use `long` for counts. Subarray counts grow quadratically.

## Recall
<details><summary>Answer</summary>

Why is "Exactly K" computed as `AtMost(K) − AtMost(K − 1)` rather than counted directly? A subarray with at most K distinct values is either exactly K or at most K−1. Subtracting the second count from the first leaves exactly the subarrays with exactly K.
</details>
