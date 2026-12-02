# 02 Strings and runes
Status: `new`

## Objectives
- **Objective 1: read bytes** and count ASCII letters quickly.
- **Objective 2: iterate characters** safely with `range`, which yields runes.
- **Objective 3: build strings efficiently** with `strings.Builder`.

```
Strings
├── Obj 1: bytes      → s[i] is a byte; s[i] - 'a' gives the letter index
├── Obj 2: characters → for _, r := range s yields runes (Unicode)
└── Obj 3: building   → var sb strings.Builder; sb.WriteByte; sb.String()
```

| # | Canonical use | Objective |
|---|---|---|
| 1 | Valid Anagram (242), byte counts | 1 |
| 2 | Longest Palindromic Substring (5), index walk | 1 |
| 3 | Integer to Roman (12), building output | 3 |

## Triggers
- Lowercase ASCII counting → `s[i] - 'a'` into `[26]int`
- Unicode or any character meaning → `range s` (runes)
- Output built in a loop → `strings.Builder`

## Visual
```
s := "héllo"
bytes:  h  0xC3 0xA9  l  l  o    len(s) = 6
runes:  h  é  l  l  o            utf8.RuneCountInString(s) = 5
```

## Code template
```go
var cnt [26]int
for i := 0; i < len(s); i++ {
    cnt[s[i]-'a']++             // s[i] is a byte; 'a' is a rune constant
}

for _, r := range s {           // r is a rune
    _ = r
}

var sb strings.Builder
for _, r := range s {
    sb.WriteRune(unicode.ToUpper(r))
}
out := sb.String()

n, err := strconv.Atoi("42")    // string to int, with an error
str := strconv.Itoa(42)         // int to string
```

## Complexity
| Operation | Time |
|---|---|
| `len(s)`, `s[i]` | O(1) |
| `range s` | O(n) |
| `s += x` in a loop | O(n^2) total; use `strings.Builder` |
| `strings.Builder` appends | O(1) amortised |

## Pitfalls
- `s[i]` is a byte, not a character. For non-ASCII text, iterate with `range`.
- `len(s)` counts bytes. For the number of characters use `utf8.RuneCountInString(s)`.
- `string` is immutable. Use `[]byte(s)` to change bytes, then `string(b)`.
- Compare a byte to a rune constant directly (`s[i] == 'a'`); both are integer types.

## Recall
How do you count lowercase letters in Go without a map, and why does it work?

<details><summary>Answer</summary>

Use `var cnt [26]int` and `cnt[s[i]-'a']++` for each byte. Lowercase ASCII letters are consecutive byte values from `'a'` (97) to `'z'` (122), so subtracting `'a'` gives an index from 0 to 25.
</details>
