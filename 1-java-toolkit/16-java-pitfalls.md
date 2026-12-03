# 16 Java pitfalls checklist
Status: `new`

Run through this list before submitting any interview solution.

| # | Pitfall | Fix |
|---|---|---|
| 1 | `Integer == Integer` outside −128..127 | `.equals()` or unbox to `int` |
| 2 | Integer overflow in `mid = (lo + hi) / 2` | `lo + (hi - lo) / 2` |
| 3 | Overflow in products or sums | use `long` |
| 4 | Comparator `(a, b) -> a - b` overflows | `Integer.compare(a, b)` |
| 5 | `Integer[]` vs `int[]` in sort with comparator | use `Integer[]` or `int[][]` |
| 6 | `List<int[]>` contains references; `contains` uses identity | compare with `Arrays.equals` or use a `record` key |
| 7 | `new ArrayList[n]` is raw and warns | `List<Integer>[] adj = new ArrayList[n];` with a suppress warning, or `List<List<Integer>>` |
| 8 | Custom key without `equals`/`hashCode` | override both, or use a `record` |
| 9 | Modifying a collection during for-each | iterator `remove`, or reverse index loop |
| 10 | `%` on negative numbers returns negative | `Math.floorMod(a, m)` |
| 11 | `char` arithmetic gives int | cast: `(char) (c + 1)` |
| 12 | `s.substring(i, i+1) == "a"` | `s.charAt(i) == 'a'` |
| 13 | `String +=` in loop | `StringBuilder` |
| 14 | `Arrays.asList` is fixed size | wrap in `new ArrayList<>(...)` |
| 15 | `remove(int)` vs `remove(Object)` on List<Integer> | `remove(Integer.valueOf(x))` |
| 16 | Deep recursion overflows stack (~10⁴ frames) | iterative version, or explicit stack |
| 17 | `Queue.remove()` / `Deque.pop()` throw on empty | `poll()` / `pollFirst()` |
| 18 | `HashMap.get` returns null; unboxing throws NPE | `getOrDefault` |
| 19 | `Math.abs(Integer.MIN_VALUE)` stays negative | avoid `abs` on the minimum value, or use `long` |
| 20 | `Arrays.sort` on `int[]` with a range out of bounds | check `from`/`to` |

## Objectives
- **Objective 1: prevent overflow** in indices, sums, products, and comparators.
- **Objective 2: prevent identity and boxing bugs**: `==` on objects, null unboxing.
- **Objective 3: prevent collection-modification and view bugs**: for-each removal, fixed-size lists.
- **Objective 4: prevent arithmetic surprises**: negative modulo, char math, absolute minimum.

```
Pitfalls checklist
├── Obj 1: overflow        → lo + (hi − lo) / 2, long products, Integer.compare
├── Obj 2: identity        → equals, unbox safely, getOrDefault
├── Obj 3: mutation        → iterator remove, new ArrayList<>(Arrays.asList(...))
└── Obj 4: arithmetic      → floorMod, (char) casts, abs(MIN_VALUE)
```

| # | Where it appears | Objective |
|---|---|---|
| 1 | Binary Search (704), mid calculation | 1 |
| 2 | Merge Intervals (56), subtraction comparator | 1 |
| 3 | Valid Anagram (242), character offset | 4 |
| 4 | Remove Element (27), removing during iteration | 3 |

## Recall

Name two overflow risks in a binary search and in a comparator.

<details><summary>Answer</summary>

Binary search: `(lo + hi) / 2` overflows; use `lo + (hi - lo) / 2`. Comparator: `a - b` overflows; use `Integer.compare`.
</details>
