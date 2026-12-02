# 08 Binary Tree
Status: `new`

## Objectives
- **Objective 1: transform the shape** of the tree node by node (invert, mirror).
- **Objective 2: check symmetry** between left and right subtrees.
- **Objective 3: compute across a node** using both children at once.

```
Binary tree
├── Obj 1: transform   → swap left and right at each node
├── Obj 2: symmetry    → compare left.left with right.right, left.right with right.left
└── Obj 3: across node → best value through this node = left + right
```

| # | Canonical use | Objective |
|---|---|---|
| 1 | Invert Binary Tree (226) | 1 |
| 2 | Symmetric Tree (101) | 2 |
| 3 | Diameter of Binary Tree (543) | 3 |

## Triggers
- Each node has at most 2 children → binary tree
- Recursive problems on left/right subtrees → binary tree

## Visual
```
Full (every node 0 or 2 children)   Complete (filled left to right)   Perfect (all leaves same depth)
        1                                 1                                  1
      /   \                             /   \                            /       \
     2     3                           2     3                          2         3
    / \   / \                         / \   /                          / \       / \
   4   5 6   7                       4   5 6                          4   5     6   7
```

## Representation
- Node: `val`, `left`, `right`.
- Complete binary tree in an array: children of `i` are `2i+1`, `2i+2`; parent of `i` is `(i-1)/2`.

## Java template
```java
class TreeNode {
    int val; TreeNode left, right;
    TreeNode(int v) { val = v; }
}
```

## Operations
| Operation | Time |
|---|---|
| traversal (any) | O(n) |
| height | O(n) |
| space (recursion) | O(height) |

## Pitfalls
- Null children: always check before using.
- Balanced vs unbalanced changes recursion depth: O(log n) vs O(n).

## Recall
<details><summary>Answer</summary>

In an array-backed complete binary tree, what are the children of index 3? 7 and 8.
</details>
