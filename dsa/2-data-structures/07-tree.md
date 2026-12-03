# 07 Tree (general)
Status: `new`

## Objectives
- **Objective 1: measure structure**: depth, height, size, number of leaves.
- **Objective 2: find a common ancestor or path** between two nodes.
- **Objective 3: compare two trees** node by node.

```
Tree
├── Obj 1: measure      → height(node) = 1 + max(height(children))
├── Obj 2: ancestry     → parent links or recursive search
└── Obj 3: compare      → walk both trees in step
```

| # | Canonical use | Objective |
|---|---|---|
| 1 | Maximum Depth of Binary Tree (104) | 1 |
| 2 | Lowest Common Ancestor of a Binary Tree (236) | 2 |
| 3 | Same Tree (100) | 3 |

## Triggers
- Hierarchical data, parent-child relations → tree
- Traversal, height, depth questions → tree

## Visual
```
          A        ← root (depth 0)
        /   \
       B     C     ← depth 1
      / \     \
     D   E     F   ← leaves: D, E, F
height(tree) = 2 (longest root→leaf edges)
depth(E) = 2, height(B) = 1
```

## Representation
- Nodes and edges; no cycles; exactly one path between any two nodes.
- Stored as node objects with child references, or as an array (for complete trees).
- A tree with n nodes has n − 1 edges.

## Operations
| Term | Meaning |
|---|---|
| root | node with no parent |
| leaf | node with no children |
| depth | edges from root to node |
| height | edges on longest path from node to leaf |

## Pitfalls
- Height is measured in edges in most interview problems; check the definition in the question (some count nodes).
- Recursion depth equals tree height; a skewed tree can overflow the stack.

## Recall
<details><summary>Answer</summary>

A tree has 10 nodes. How many edges? 9.
</details>
