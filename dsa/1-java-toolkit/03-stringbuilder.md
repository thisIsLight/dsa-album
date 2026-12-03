# 03 StringBuilder
Status: `new`

## Objectives
- **Objective 1: build output in a loop** without quadratic copying.
- **Objective 2: edit characters in place**: set, delete at the end, reverse.
- **Objective 3: produce one final string** with a single `toString()`.

```
StringBuilder
├── Obj 1: build        → append in loop, O(1) amortized
├── Obj 2: edit         → setCharAt, deleteCharAt(last), reverse
└── Obj 3: finish       → toString() once
```

| # | Canonical use | Objective |
|---|---|---|
| 1 | Reverse Words in a String (151) | 2 |
| 2 | Add Binary (67) | 1 |
| 3 | Integer to Roman (12) | 1 |
| 4 | Zigzag Conversion (6) | 2 |

## Triggers
- Build or edit a string many times → `StringBuilder`
- Need to reverse or insert in a string → `StringBuilder`
- Final result needed as `String` → `toString()` once at the end

## Visual
```
StringBuilder sb = new StringBuilder();
sb.append('a');      [a]
sb.append("bc");     [a b c]        mutable, grows in place
sb.reverse();        [c b a]
sb.setCharAt(0,'x'); [x b a]
sb.toString();       "xba"          one copy at the end
```

## Java template
```java
StringBuilder sb = new StringBuilder();
sb.append(c);                  // char or String
sb.insert(0, c);               // O(n): shifts everything
sb.deleteCharAt(sb.length() - 1);  // O(1) at the end
sb.setCharAt(i, c);
char ch = sb.charAt(i);
sb.reverse();
int len = sb.length();
String result = sb.toString();
```

## Complexity
| Operation | Time |
|---|---|
| `append` (end) | O(1) amortized |
| `deleteCharAt(last)` | O(1) |
| `insert(0, x)` / delete at front | O(n) |
| `setCharAt`, `charAt` | O(1) |
| `reverse` | O(n) |
| `toString` | O(n) |

## Pitfalls
- `insert(0, …)` in a loop is O(n²). Use a `Deque` or build backward and reverse.
- `StringBuilder` is not thread-safe. Use `StringBuffer` only if threads share it (rare in interviews).
- `sb.equals(other)` compares identity, not content. Call `toString()` first.
- Forgetting `toString()` returns the object, not text, in some APIs.

## Recall
<details><summary>Answer</summary>

Why does `sb.insert(0, c)` in a loop cost O(n²)? Each insert at the front shifts all existing characters. Append and reverse at the end instead.
</details>
