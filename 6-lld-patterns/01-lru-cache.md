# 6.1 LRU Cache
Status: `new`
Structures: [HashMap](../1-java-toolkit/05-hashmap.md), [composite](../2-data-structures/17-lru-composite.md)

## Prompt
Design a cache with `get(key)` and `put(key, value)` in O(1). When full, evict the least recently used entry.

## Visual
```
HashMap: key → node
Doubly linked list: head ⇄ [MRU] ⇄ ... ⇄ [LRU] ⇄ tail
                    (sentinels: head and tail, no real data)

get(k):  map hit → unlink node, insert after head, return value
put(k):  exists → update + move to head
         new → if full: remove tail.prev from list and map; add new at head
```

## Java template
```java
class LRUCache {
    private static class Node {
        int key, val; Node prev, next;
        Node(int k, int v) { key = k; val = v; }
    }
    private final int cap;
    private final Map<Integer, Node> map = new HashMap<>();
    private final Node head = new Node(0, 0), tail = new Node(0, 0);

    LRUCache(int capacity) {
        cap = capacity;
        head.next = tail; tail.prev = head;
    }

    public int get(int key) {
        Node n = map.get(key);
        if (n == null) return -1;
        remove(n); addToFront(n);
        return n.val;
    }

    public void put(int key, int value) {
        Node n = map.get(key);
        if (n != null) {
            n.val = value; remove(n); addToFront(n);
            return;
        }
        if (map.size() == cap) {
            Node lru = tail.prev;
            remove(lru); map.remove(lru.key);
        }
        Node created = new Node(key, value);
        map.put(key, created); addToFront(created);
    }

    private void remove(Node n) { n.prev.next = n.next; n.next.prev = n.prev; }
    private void addToFront(Node n) {
        n.next = head.next; n.prev = head;
        head.next.prev = n; head.next = n;
    }
}
```

## Complexity
get and put: O(1). Space O(capacity).

## Pitfalls
- Update the map on eviction, or stale keys remain.
- Sentinels remove null checks at both ends.
- `put` on an existing key must not evict.

## Clarifying questions
- Capacity is always > 0?
- Is `get` on a miss `-1`?
- Are values int or generic?

## Recall
<details><summary>Answer</summary>

Why use a doubly linked list rather than a singly linked one? Removing a node in O(1) needs its predecessor; a doubly linked list stores it directly.
</details>
