# 12 Stack
Status: `new`

## Objectives
- **Objective 1: last-in-first-out processing**: undo, nesting, reversal.
- **Objective 2: match pairs** such as brackets and tags.
- **Objective 3: next greater or smaller element** with a monotonic stack.
- **Objective 4: iterative DFS** without recursion.

```
Stack
├── Obj 1: LIFO          → push, pop, peek
├── Obj 2: matching      → push opener, pop on closer, compare
├── Obj 3: monotonic     → pop while top is worse than current
└── Obj 4: iterative DFS → push neighbours, pop to visit
```

| # | Canonical use | Objective |
|---|---|---|
| 1 | Valid Parentheses (20) | 2 |
| 2 | Min Stack (155) | 1 |
| 3 | Daily Temperatures (739) | 3 |
| 4 | Decode String (394) | 1 |

## Triggers
- LIFO: undo, matching brackets, DFS (iterative), next greater element → stack
- Use `ArrayDeque` as the stack, not `java.util.Stack`

## Visual
```
Deque<Integer> st = new ArrayDeque<>();   push at head

push(1)   [1]
push(2)   [2, 1]        ← top is the front
push(3)   [3, 2, 1]
pop()     returns 3  → [2, 1]
peek()    returns 2  (no removal)
```

## Java template
```java
Deque<Integer> st = new ArrayDeque<>();
st.push(x);          // add at top
st.pop();            // remove top, throws if empty
st.peek();           // top, null if empty
st.isEmpty();

// Bracket matching
Deque<Character> stack = new ArrayDeque<>();
for (char c : s.toCharArray()) {
    if (c == '(') stack.push(c);
    else if (!stack.isEmpty()) stack.pop();
    else return false;
}
return stack.isEmpty();
```

## Complexity
| Operation | Time |
|---|---|
| `push`, `pop`, `peek` | O(1) |
| `isEmpty` | O(1) |

## Pitfalls
- `java.util.Stack` extends `Vector` (synchronized, slower). Interviewers expect `ArrayDeque`.
- On an empty `ArrayDeque`, `pop()` throws `NoSuchElementException`, while `peek()` returns null. Check `isEmpty()` first, or use `pollFirst`/`peekFirst`.
- Mixing `push` with `add`/`removeLast` on the same deque breaks LIFO. Stick to `push`/`pop`/`peek` (head end).
- `ArrayDeque` does not allow null. Pushing null throws `NullPointerException`.

## Recall
<details><summary>Answer</summary>

Why is `ArrayDeque` preferred over `java.util.Stack`? `Stack` extends `Vector`, which is synchronized and slower. `ArrayDeque` is unsynchronized and offers `push`/`pop`/`peek` at the head.
</details>
