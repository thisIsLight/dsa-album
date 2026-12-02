# 02 String
Status: `new`

## Objectives
- **Objective 1: read characters** by index and convert them to numbers for counting.
- **Objective 2: slice and compare** substrings, prefixes and suffixes.
- **Objective 3: build strings efficiently** from many pieces.

```
Strings
├── Obj 1: characters   → s[i], s.charCodeAt(i) - 97
├── Obj 2: substrings   → s.slice(i, j), end index excluded
└── Obj 3: building     → push pieces to an array, then join('')
```

| # | Canonical use | Objective |
|---|---|---|
| 1 | Valid Anagram (242), counts by char code | 1 |
| 2 | Longest Palindromic Substring (5), slice | 2 |
| 3 | Integer to Roman (12), building output | 3 |

## Triggers
- Count letters → `charCodeAt(i) - 97` into an array of 26
- Need a substring → `slice(i, j)` (end excluded)
- Build output in a loop → array of parts, `join('')` at the end

## Visual
```
s = "abc"
index:  0    1    2
char:   a    b    c
s.slice(1, 3) → "bc"    (indices 1 and 2; end 3 excluded)
```

## Code template
```js
// Letter counts
const cnt = new Array(26).fill(0);
for (let i = 0; i < s.length; i++) cnt[s.charCodeAt(i) - 97]++;

// Build output
const parts = [];
for (const ch of s) parts.push(ch.toUpperCase());
const out = parts.join('');

// Reverse by code point (safe for emoji)
const rev = [...s].reverse().join('');

// Compare characters
const isVowel = 'aeiou'.includes(ch);
```

## Complexity
| Operation | Time |
|---|---|
| `s[i]`, `charCodeAt(i)` | O(1) |
| `slice(i, j)` | O(j - i) (copies) |
| `s += x` in a loop | O(n^2) worst case in theory; use an array and `join` |
| `join` of k parts | O(total length) |

## Pitfalls
- Strings are immutable: `s[0] = 'x'` does nothing. Build a new string or use an array of characters.
- `s.split('')` splits UTF-16 code units; `[...s]` splits code points. Use spread for emoji.
- `substring(i, j)` and `slice(i, j)` both exclude `j`, but `slice` accepts negative indices and `substring` swaps reversed arguments. Stick to `slice`.
- Compare strings with `===`. Do not compare with `<` for ordering unless you want code-unit order.

## Recall
How do you count the letters of a lowercase string into an array indexed 0 to 25?

<details><summary>Answer</summary>

Create `const cnt = new Array(26).fill(0)`, then for each index `i` run `cnt[s.charCodeAt(i) - 97]++`. `'a'` has code 97, so `'a' - 97` is 0 and `'z'` maps to 25.
</details>
