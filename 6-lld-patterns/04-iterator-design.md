# 6.4 Iterator Design
Status: `new`

## Prompt
Implement an iterator over a nested structure (e.g., a list of lists) or a custom collection, with `hasNext()` and `next()`.

## Visual
```
Nested: [[1, 2], [], [3, [4, 5]]]
Flatten lazily with a stack of iterators:
stack: [it(outer)] → [it(inner [1,2])] → ...
hasNext(): advance until top element is available
```

## Java template
```java
class NestedIterator implements Iterator<Integer> {
    private final Deque<Iterator<NestedInt>> stack = new ArrayDeque<>();
    private Integer nextVal;

    NestedIterator(List<NestedInt> list) { stack.push(list.iterator()); }

    @Override public boolean hasNext() {
        while (!stack.isEmpty()) {
            if (!stack.peek().hasNext()) { stack.pop(); continue; }
            NestedInt ni = stack.peek().next();
            if (ni.isInteger()) { nextVal = ni.getInteger(); return true; }
            stack.push(ni.getList().iterator());
        }
        return false;
    }

    @Override public Integer next() {
        if (!hasNext()) throw new NoSuchElementException();
        return nextVal;
    }
}
```

## Complexity
Amortized O(1) per call; O(depth) space.

## Pitfalls
- `hasNext()` must be idempotent: calling it twice must not skip elements.
- Throw `NoSuchElementException` in `next()` when empty.
- Ask whether the source can change during iteration (fail-fast vs weakly consistent).

## Clarifying questions
- Is the structure mutable during iteration?
- Are there empty nested lists?

## Recall
<details><summary>Answer</summary>

Why must `hasNext()` not consume an element? Because callers may call it several times; it should only look ahead and cache the next value.
</details>
