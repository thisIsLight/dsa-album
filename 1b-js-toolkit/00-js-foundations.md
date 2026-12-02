# 00 JavaScript foundations
Status: `new`

## Objectives
- **Objective 1: know the value types**: number, string, boolean, BigInt, plus objects and arrays.
- **Objective 2: compare values correctly**: always use `===` and `!==`.
- **Objective 3: declare small shapes**: arrays for pairs, classes for nodes, `Map` for dictionaries.

```
JavaScript foundations
├── Obj 1: value types   → number for most math, BigInt for huge integers
├── Obj 2: comparison    → === (no type coercion), never ==
└── Obj 3: small shapes  → [a, b] pair, class Node, Map for keys
```

| # | Canonical use | Objective |
|---|---|---|
| 1 | Two Sum (1), values in a Map | 1 |
| 2 | Valid Anagram (242), character counting | 1 |
| 3 | Design LRU Cache (146), node class | 3 |

## Triggers
- Need a number, a flag, or a char → `number`, `boolean`, or a one-character `string`
- Value may exceed 2^53 → `BigInt` (`10n`)
- Need a pair or small node → array `[a, b]` or `class Node`

## Visual
```
Value types                         Objects (stored by reference)
number   64-bit float, exact to 2^53  Array   [1, 2, 3]
BigInt   arbitrary integer, 10n       Map     key → value, any key type
string   immutable UTF-16             Object  {}  string keys only
boolean  true / false                 class   your node or helper type
undefined, null                       Set     unique values
```
```
[1, 2] === [1, 2]   → false   (two different objects)
1 === "1"           → false   (no coercion)
1 == "1"            → true    (coercion, avoid)
```

## Code template
```js
// Numbers and BigInt
let x = 5;
let big = 2n ** 64n;          // BigInt literal ends in n; cannot mix with number

// Strict comparison
if (a === b) { /* ... */ }

// Small node class
class Node {
  constructor(val) { this.val = val; this.next = null; }
}

// Pair as an array; sort by first element
const pairs = [[2, 'b'], [1, 'a']];
pairs.sort((p, q) => p[0] - q[0]);

// Arrow function; const for values that do not change
const sum = (a, b) => a + b;
```

## Complexity
Primitive operations are O(1). Creating an array or object is O(size) for its contents.

## Pitfalls
- `==` converts types: `0 == ""` and `null == undefined` are both true. Use `===`.
- `typeof null` is `"object"`. Check `x === null` directly.
- `NaN !== NaN`. Use `Number.isNaN(x)` to test for NaN.
- Numbers are doubles: integers above `Number.MAX_SAFE_INTEGER` (2^53 - 1) lose precision. Use BigInt.
- `let` and `const` are block-scoped; `var` is function-scoped. Prefer `let` and `const`.

## Recall
What is the difference between `==` and `===`, and which one do you use in a solution?

<details><summary>Answer</summary>

`==` converts both sides to a common type before comparing, so `0 == ""` is true. `===` compares type and value with no conversion. Use `===` in every solution, because coercion hides bugs.
</details>
