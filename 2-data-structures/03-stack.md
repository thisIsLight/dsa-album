# 03 Stack (structure)
Status: `new`
Java tool: see [12 Stack](../1-java-toolkit/12-stack.md)

## Objectives
- **Objective 1: return the most recent item first** (LIFO).
- **Objective 2: track a running minimum or maximum** alongside the stack.
- **Objective 3: evaluate nested or postfix structure**.

```
Stack
├── Obj 1: LIFO               → push, pop, peek
├── Obj 2: auxiliary tracking → parallel stack holding the current min
└── Obj 3: nesting / postfix  → push operands, pop two on each operator
```

| # | Canonical use | Objective |
|---|---|---|
| 1 | Valid Parentheses (20) | 1 |
| 2 | Min Stack (155) | 2 |
| 3 | Evaluate Reverse Polish Notation (150) | 3 |

## Triggers
- Most recent item first → stack
- Matching, nesting, undo, "previous greater element" → stack

## Visual
```
push(1) push(2) push(3)      pop() → 3
   ┌───┐                        ┌───┐
   │ 3 │ ← top                  │ 2 │ ← top
   │ 2 │                        │ 1 │
   │ 1 │                        └───┘
   └───┘
```

## Representation
- LIFO: one end (top) is the only access point.
- Backed by an array (resizing) or linked nodes.

## Operations
| Operation | Time |
|---|---|
| push, pop, peek | O(1) |
| search | O(n) |

## Pitfalls
- Popping an empty stack is an error; check before pop.
- A stack reverses order; if you need FIFO, use a queue.

## Recall
<details><summary>Answer</summary>

After push(4), push(7), pop(), what is on top? 4.
</details>
