# 12 Tree Traversals
Status: `new`
Java tool: [Binary tree](../2-data-structures/08-binary-tree.md)

## Objectives
- **Objective 1: produce a visit order**: preorder, inorder, or postorder output.
- **Objective 2: process level by level**: BFS with a queue, one level per batch.
- **Objective 3: compute a property bottom-up**: height, diameter, balance, validity.
- **Objective 4: answer path questions**: root-to-leaf sums or the best path between any two nodes.

```
Tree traversals
├── Obj 1: visit order           → preorder / inorder / postorder recursion
├── Obj 2: levels                → queue, capture size before each level
├── Obj 3: bottom-up property    → return a value from children, track a global answer
└── Obj 4: paths                 → pass the running sum down; combine two branches at a node
```

| # | Problem | Objective |
|---|---|---|
| 1 | Binary Tree Inorder Traversal (94) | 1 |
| 2 | Binary Tree Level Order Traversal (102) | 2 |
| 3 | Validate Binary Search Tree (98) | 3 |
| 4 | Diameter of Binary Tree (543) | 3 |
| 5 | Binary Tree Maximum Path Sum (124) | 4 |

## Triggers
- Visit all nodes → traversal (DFS or BFS)
- Order matters: preorder (copy/serialize), inorder (sorted BST), postorder (delete, compute from children)
- Level by level → BFS with a queue

## Visual
```
        1
      /   \
     2     3
    / \
   4   5

preorder  (node, L, R): 1 2 4 5 3
inorder   (L, node, R): 4 2 5 1 3
postorder (L, R, node): 4 5 2 3 1
level     (BFS):        1 | 2 3 | 4 5
```

## Java template
```java
void inorder(TreeNode n, List<Integer> out) {
    if (n == null) return;
    inorder(n.left, out);
    out.add(n.val);
    inorder(n.right, out);
}

List<List<Integer>> levels(TreeNode root) {
    List<List<Integer>> res = new ArrayList<>();
    if (root == null) return res;
    Queue<TreeNode> q = new ArrayDeque<>();
    q.offer(root);
    while (!q.isEmpty()) {
        int sz = q.size();
        List<Integer> level = new ArrayList<>();
        for (int i = 0; i < sz; i++) {
            TreeNode n = q.poll();
            level.add(n.val);
            if (n.left != null) q.offer(n.left);
            if (n.right != null) q.offer(n.right);
        }
        res.add(level);
    }
    return res;
}
```

## Complexity
Time O(n), space O(h) for DFS recursion, O(w) for BFS (w = max width).

## Pitfalls
- Null root: return early.
- Level BFS needs `sz = q.size()` captured before the inner loop.
- Iterative inorder needs an explicit stack; easy to get wrong, practice it.

## Recall
<details><summary>Answer</summary>

Which traversal yields the sorted values of a BST, and why? Inorder: left, node, right visits keys in ascending order.
</details>
