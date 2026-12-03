# 02 String
Status: `new`

## Objectives
- **Objective 1: read characters and length** by index.
- **Objective 2: compare and search text** by content.
- **Objective 3: count characters** with `c - 'a'` and a frequency array.
- **Objective 4: slice substrings** with correct bounds.

```
String
├── Obj 1: read          → charAt(i), length()
├── Obj 2: compare       → equals, indexOf
├── Obj 3: count         → int[26], c − 'a'
└── Obj 4: slice         → substring(l, r), r excluded
```

| # | Canonical use | Objective |
|---|---|---|
| 1 | Valid Palindrome (125) | 1 |
| 2 | Valid Anagram (242) | 3 |
| 3 | Longest Common Prefix (14) | 2 |
| 4 | Reverse String (344) | 1 |

## Triggers
- Read characters by index → `charAt`
- Compare text → `equals`, never `==`
- Build a string in a loop → `StringBuilder` (see page 03)
- Count or check characters → `int[26]` frequency array

## Visual
```
String s = "dsa";

index:   0    1    2
char:   'd'  's'  'a'      s.charAt(1) → 's'
                          s.length()  → 3 (method)

String is immutable:
s = s + "x"  creates a NEW string each time  → O(n) per concat
```

## Java template
```java
String s = "abcabc";
int n = s.length();                  // method
char c = s.charAt(i);
char[] arr = s.toCharArray();        // mutable copy, sort or edit
String sub = s.substring(l, r);      // [l, r)
boolean eq = s.equals(t);
boolean ci = s.equalsIgnoreCase(t);
int idx = s.indexOf('c');
String joined = String.join(",", list);
String fromArr = new String(arr);    // back from char[]

// Letter counting
int[] freq = new int[26];
for (char ch : s.toCharArray()) freq[ch - 'a']++;
```

## Complexity
| Operation | Time |
|---|---|
| `charAt`, `length` | O(1) |
| `substring` | O(k), k = result length (copies) |
| `equals` | O(n) |
| `indexOf` | O(n·m) naive |
| concatenation in a loop | O(n²) total |

## Pitfalls
- `==` compares references. Use `equals`.
- `s.charAt(i) == 'a'` is fine, but `s.substring(i, i+1) == "a"` is wrong.
- `substring(l, r)` excludes `r`.
- `charAt` out of range throws `StringIndexOutOfBoundsException`.
- Strings are immutable: `s.toUpperCase()` returns a new string; the original is unchanged.

## Recall
<details><summary>Answer</summary>

Why is building a string with `s += c` in a loop slow, and what do you use instead? Each `+=` copies the whole string (O(n) per step, O(n²) total). Use `StringBuilder` and call `toString()` once.
</details>
