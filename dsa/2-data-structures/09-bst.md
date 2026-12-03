# 09 BST (Binary Search Tree)
Status: `new`

## Objectives
- **Objective 1: search and insert** by comparing against the ordering rule.
- **Objective 2: validate the ordering** over the whole tree (value ranges).
- **Objective 3: pick the k-th element** in sorted order.

```
BST
├── Obj 1: search / insert   → go left if smaller, right if larger
├── Obj 2: validate          → every node within (min, max)
└── Obj 3: k-th              → inorder traversal, stop at k
```

| # | Canonical use | Objective |
|---|---|---|
| 1 | Insert into a Binary Search Tree (701) | 1 |
| 2 | Validate Binary Search Tree (98) | 2 |
| 3 | Kth Smallest Element in a BST (230) | 3 |

## Triggers
- Ordered data with insert/search/delete → BST
- Floor, ceiling, kth smallest, range queries → BST (or TreeMap in Java)

## Visual
```
Ordering property: left < node < right

          8
        /   \
       3     10
      / \      \
     1   6      14
        / \    /
       4   7  13

search(6): 6 < 8 → left; 6 > 3 → right; found.
```

## Representation
- Binary tree with ordering invariant.
- Inorder traversal gives sorted order.

## Java template
```java
TreeNode insert(TreeNode root, int v) {
    if (root == null) return new TreeNode(v);
    if (v < root.val) root.left = insert(root.left, v);
    else if (v > root.val) root.right = insert(root.right, v);
    return root;
}

boolean search(TreeNode root, int v) {
    while (root != null) {
        if (v == root.val) return true;
        root = v < root.val ? root.left : root.right;
    }
    return false;
}
```

## Operations
| Operation | Average (balanced) | Worst (skewed) |
|---|---|---|
| search, insert, delete | O(log n) | O(n) |
| min, max | O(log n) | O(n) |
| inorder traversal | O(n) | O(n) |

## Pitfalls
- Inserting sorted data makes a skewed tree: O(n) per operation. Use a self-balancing tree (red-black, which Java's TreeMap uses).
- Delete has three cases: leaf, one child, two children (replace with inorder successor).

## Recall
<details><summary>Answer</summary>

Why does inorder traversal of a BST produce sorted output? Inorder visits left, node, right, and the BST invariant makes that order ascending.
</details>
