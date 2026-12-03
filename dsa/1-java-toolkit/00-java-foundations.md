# 00 Java foundations
Status: `new`

## Objectives
- **Objective 1: choose the right type** for a value: primitive, wrapper, or reference.
- **Objective 2: compare values correctly**: `==` for primitives, `equals` for objects.
- **Objective 3: declare small typed containers**: nodes, pairs, and comparators with lambdas.

```
Java foundations
├── Obj 1: type choice        → primitive for math, wrapper for collections
├── Obj 2: comparison         → == on identity, equals on content
└── Obj 3: small types        → static nested class, record, lambda
```

| # | Canonical use | Objective |
|---|---|---|
| 1 | Two Sum (1), values in a HashMap | 1 |
| 2 | Valid Anagram (242), character counting | 1 |
| 3 | Design LRU Cache (146), node class | 3 |

## Triggers
- Need a number, a flag, or a char → pick the primitive type
- Need a collection element or a generic → wrapper type (`Integer`, `Long`)
- Need a small pair or node → `record` or a `static` nested class

## Visual
```
Primitives (stored by value)        Reference types (stored as pointer)
int   32-bit   -2^31 .. 2^31-1      Integer  wrapper, nullable
long  64-bit   -2^63 .. 2^63-1      String   immutable object
char  16-bit   'a' = 97             int[]    object, length fixed
boolean                              List<T>  object, generic
double 64-bit                        Node     your class
```
```
Integer a = 127, b = 127;  a == b   → true   (cached -128..127)
Integer c = 128, d = 128;  c == d   → false  (new objects)
                           c.equals(d) → true
```

## Java template
```java
// Primitives and boxing
int x = 5;
Integer boxed = x;          // autoboxing
int back = boxed;           // unboxing (NPE if null)

// Generic collection needs a wrapper
List<Integer> nums = new ArrayList<>();

// Static nested class for a node
static class Node {
    int val; Node next;
    Node(int val) { this.val = val; }
}

// Record for a pair key (Java 16+), gives equals/hashCode/toString
record Point(int r, int c) {}

// Lambda and method reference
Comparator<int[]> byFirst = (a, b) -> Integer.compare(a[0], b[0]);
Comparator<Integer> natural = Integer::compare;

var map = new HashMap<String, Integer>();   // var: type inferred
```

## Complexity
Primitive ops: O(1). Boxing and unboxing: O(1) each, but allocates objects (slower in hot loops).

## Pitfalls
- `==` on `Integer` compares references; use `.equals()` or unbox first.
- Unboxing a `null` throws `NullPointerException`.
- Generics take objects only: `List<int>` does not compile; use `List<Integer>`.
- `int` overflows silently past 2^31-1. Use `long` for products and sums that can grow.
- `char` is numeric: `'a' + 1` is `98` (int), not `'b'`.

## Recall
<details><summary>Answer</summary>

Why does `Integer a=1000, b=1000; a==b` print false, and what should you write instead? Because the cache covers only -128..127, so these are two objects. Use `a.equals(b)` or `a.intValue() == b`.
</details>
