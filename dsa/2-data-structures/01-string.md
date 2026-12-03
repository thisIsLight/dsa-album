# 01 String (structure)
Status: `new`
Java tool: see [02 String](../1-java-toolkit/02-string.md), [03 StringBuilder](../1-java-toolkit/03-stringbuilder.md)

## Objectives
- **Objective 1: represent immutable text** and read it by index.
- **Objective 2: compare text by content**, not by reference.
- **Objective 3: build text incrementally** without repeated concatenation.

```
String
├── Obj 1: read         → charAt(i), length()
├── Obj 2: compare      → equals, hashCode cached for map keys
└── Obj 3: build        → StringBuilder, then toString()
```

| # | Canonical use | Objective |
|---|---|---|
| 1 | Valid Palindrome (125) | 1 |
| 2 | Longest Common Prefix (14) | 2 |
| 3 | Reverse String (344) | 1 |

## Triggers
- Text problem → think: immutable sequence of chars
- Repeated modification → switch to a mutable buffer

## Visual
```
"dsa" in memory (Java 9+ compact strings: byte[] if all Latin-1)

  String object
  ├── value: [ 'd' | 's' | 'a' ]   (byte[] internally)
  └── hash: cached lazily

String pool: literals "dsa" are shared; new String("dsa") is a new object
```

## Representation
- Backed by a `byte[]` (Latin-1 or UTF-16) since Java 9 (compact strings).
- Immutable: every change creates a new object.
- `hashCode` is computed once and cached.
- Literals live in the string pool and are reused.

## Operations
| Operation | Time |
|---|---|
| `charAt`, `length` | O(1) |
| `substring` | O(k) copy |
| `equals` | O(n) |
| concatenation | O(n + m) per concat |

## Pitfalls
- `s += c` in a loop is O(n²).
- `==` compares references; pooled literals can make it look correct by accident.

## Recall
<details><summary>Answer</summary>

Why is a loop doing `s = s + c` quadratic? Each concat copies the whole string, so total copying is 1 + 2 + … + n = O(n²).
</details>
