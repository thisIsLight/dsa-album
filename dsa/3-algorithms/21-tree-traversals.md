# 21 Tree Traversals
Status: `new`
Tags: tree, traversal
Group: Trees
Book ref: ch. 14.1, 14.4
Java tool: [Binary tree](../2-data-structures/08-binary-tree.md), [Queue](../2-data-structures/04-queue.md)

## Objectives
- **Objective 1: produce a visit order**: preorder, inorder, or postorder.
- **Objective 2: process level by level**: BFS with a queue, one level per batch.
- **Objective 3: compute a property bottom-up**: height, balance, validity.
- **Objective 4: answer path questions**: root-to-leaf sums and the best path through a node.

| # | Problem | Objective |
|---|---|---|
| 1 | Binary Tree Inorder Traversal (94) | 1 |
| 2 | Binary Tree Level Order Traversal (102) | 2 |
| 3 | Validate Binary Search Tree (98) | 3 |
| 4 | Diameter of Binary Tree (543) | 3 |
| 5 | Binary Tree Maximum Path Sum (124) | 4 |

## Idea
A tree traversal visits every node once in a chosen order. Depth-first orders (preorder, inorder, postorder) differ only in when the node itself is handled relative to its two subtrees. Level order uses a queue to visit nodes by depth.

## Real-life usage
- Printing a folder tree in order, or serialising a tree to store or send it.
- Level order to render an organisation chart one row per level.
- Postorder to delete a tree safely, children before parent.
- Inorder on a binary search tree to list keys in sorted order.

## Why it works
Each traversal is a recursion that handles the root in a fixed position among its children. For inorder on a BST, the left subtree holds smaller keys and the right holds larger ones, so visiting left, node, right yields sorted keys. Level order works because the queue processes all nodes of depth d before any node of depth d+1.

## Limits
- Recursion depth equals tree height. A skewed tree of 10⁵ nodes can overflow the stack; use an explicit stack.
- Traversal visits every node, so it is O(n) even when you only need one node.
- A traversal order alone does not identify a tree. Preorder with postorder is ambiguous; preorder with inorder is not.

## Complexity
| Item | Cost |
|---|---|
| Time | O(n) |
| Space | O(h) for DFS recursion, O(w) for BFS (w = widest level) |

## Implementation
```java
// Inorder: left, node, right
static void inorder(TreeNode n, List<Integer> out) {
    if (n == null) return;
    inorder(n.left, out);
    out.add(n.val);
    inorder(n.right, out);
}

// Level order: one list per depth
static List<List<Integer>> levels(TreeNode root) {
    List<List<Integer>> res = new ArrayList<>();
    if (root == null) return res;
    Queue<TreeNode> q = new ArrayDeque<>();
    q.offer(root);
    while (!q.isEmpty()) {
        int sz = q.size();                  // nodes on this level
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

// Bottom-up: maximum path sum through any node (global answer, returns best downward)
static int best;
static int maxPathSum(TreeNode root) {
    best = Integer.MIN_VALUE;
    downward(root);
    return best;
}
static int downward(TreeNode n) {
    if (n == null) return 0;
    int l = Math.max(0, downward(n.left));
    int r = Math.max(0, downward(n.right));
    best = Math.max(best, n.val + l + r);
    return n.val + Math.max(l, r);
}
```

## Variants
| Variant | Change | When to use |
|---|---|---|
| Iterative inorder | explicit stack, go left as far as possible | avoid recursion depth limits |
| Zigzag level order | alternate direction per level | Binary Tree Zigzag |
| Serialise and rebuild | preorder with null markers | storing or transmitting trees |
| Bottom-up property | return a value upward, update a global | height, diameter, balance |

## Pitfalls
- Null root: return early.
- Level order needs `sz = q.size()` captured before the inner loop.
- Iterative inorder is easy to get wrong; practise it.
- Rebuilding a tree needs preorder with inorder, or postorder with inorder, not two of the orders without inorder.

## Recall
<details><summary>Answer</summary>

Which traversal yields a BST's keys in sorted order, and why? Inorder: left, node, right. The left subtree holds smaller keys, so they come first.
</details>
