# 6.5 In-Memory Key-Value Store with Transactions
Status: `new`

## Prompt
Support `set`, `get`, `delete`, and nested transactions with `begin`, `commit`, `rollback`.

## Visual
```
Stack of layers (each a HashMap of changes; null value = deleted):

base:     {a: 1, b: 2}
tx1:      {a: 5}               begin
tx2:      {b: null}            begin
get(b) → tx2 has null → not found
rollback → drop tx2 → get(b) = 2
commit   → merge tx1 into base
```

## Java template
```java
class KVStore {
    private final Map<String, String> base = new HashMap<>();
    private final Deque<Map<String, String>> txs = new ArrayDeque<>();
    private static final String DELETED = new String("\0DELETED");

    void set(String k, String v) { current().put(k, v); }
    void delete(String k) { current().put(k, DELETED); }

    String get(String k) {
        for (Iterator<Map<String, String>> it = txs.descendingIterator(); it.hasNext(); ) {
            Map<String, String> m = it.next();
            if (m.containsKey(k)) { String v = m.get(k); return v == DELETED ? null : v; }
        }
        return base.get(k);
    }

    void begin() { txs.push(new HashMap<>()); }

    void rollback() { if (!txs.isEmpty()) txs.pop(); }

    void commit() {
        if (txs.isEmpty()) return;
        Map<String, String> top = txs.pop();
        if (txs.isEmpty()) base.putAll(top); else txs.peek().putAll(top);
    }

    private Map<String, String> current() {
        if (txs.isEmpty()) return base;
        return txs.peek();
    }
}
```

## Complexity
set, delete: O(1). get: O(number of open transactions). commit: O(changes).

## Pitfalls
- Use a sentinel for deletes; a null value is ambiguous with "not in this layer".
- `commit` with no open transaction is a no-op or error: decide and say so.
- Compare sentinels with `==` deliberately, not `.equals`, to avoid confusion with real values.

## Clarifying questions
- Behaviour when committing with no open transaction?
- Are values strings only?

## Recall
<details><summary>Answer</summary>

Why does a deleted key need a sentinel rather than just removing it from the layer? Removing it would let a lower layer's value show through; the sentinel hides that value.
</details>
