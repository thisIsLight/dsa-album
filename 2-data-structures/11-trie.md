# 11 Trie
Status: `new`

## Objectives
- **Objective 1: answer prefix queries**: does any word start with this prefix.
- **Objective 2: store and look up whole words** with an end marker.
- **Objective 3: search with wildcards** by branching on each child.

```
Trie
├── Obj 1: prefix      → walk the path, check it exists
├── Obj 2: words       → end flag at the last node
└── Obj 3: wildcard    → on '.', try every child
```

| # | Canonical use | Objective |
|---|---|---|
| 1 | Implement Trie (Prefix Tree) (208) | 1 |
| 2 | Add and Search Word (211) | 3 |
| 3 | Word Search II (212) | 2 |

## Triggers
- Prefix search, autocomplete, "does any word start with…" → trie
- Many strings sharing prefixes → trie

## Visual
```
Words: "cat", "car", "dog"

root
├── c
│   └── a
│       ├── t  (end)
│       └── r  (end)
└── d
    └── o
        └── g  (end)
```

## Representation
- Each node has up to alphabet-size children (26 for lowercase) and an end-of-word flag.
- Path from root spells a prefix.

## Java template
```java
class Trie {
    static class Node { Node[] next = new Node[26]; boolean end; }
    Node root = new Node();

    void insert(String w) {
        Node cur = root;
        for (char c : w.toCharArray()) {
            if (cur.next[c - 'a'] == null) cur.next[c - 'a'] = new Node();
            cur = cur.next[c - 'a'];
        }
        cur.end = true;
    }
}
```

## Operations
| Operation | Time |
|---|---|
| insert, search, prefix check | O(L), L = word length |
| space | O(total characters × alphabet) worst case |

## Pitfalls
- Array children of size 26 waste memory for large alphabets; use a `HashMap` child map then.
- Remember `end` flag: "car" in trie does not mean "ca" is a word.

## Recall
<details><summary>Answer</summary>

Insert "cat" and search for "ca" and "cats". What do you get? "ca" is found as a prefix but not as a word (end flag false); "cats" is not found.
</details>
