# 27 Grid Traversal
Status: `new`

## Objectives
- **Objective 1: count connected regions** (islands, lakes): DFS or BFS from each unvisited land cell.
- **Objective 2: shortest path through a grid** with walls: BFS by level.
- **Objective 3: time for a spread from many sources**: multi-source BFS, answer = last level.
- **Objective 4: find regions touching the border**: flood from the border, mark what survives.

```
Grid traversal
├── Obj 1: regions             → for each cell, flood fill, count starts
├── Obj 2: shortest path       → BFS from start, stop at target
├── Obj 3: spread time         → enqueue all sources at time 0, answer = levels − 1
└── Obj 4: border-connected    → flood from border cells first, then flip the rest
```

| # | Problem | Objective |
|---|---|---|
| 1 | Number of Islands (200) | 1 |
| 2 | Shortest Path in Binary Matrix (1091) | 2 |
| 3 | Rotting Oranges (994) | 3 |
| 4 | Surrounded Regions (130) | 4 |

## Triggers
- 2D matrix, islands, shortest path in maze, rotting oranges → grid BFS/DFS
- Count connected regions → grid DFS (flood fill)
- Multi-source spread (fire, infection) → multi-source BFS

## Visual
```
Grid:  1 1 0
       0 1 0      4-directional neighbours of (r,c):
       1 0 1      (r-1,c), (r+1,c), (r,c-1), (r,c+1)

Multi-source BFS: enqueue all sources at distance 0, then expand by level.
```

## Java template
```java
int[][] DIRS = {{1,0},{-1,0},{0,1},{0,-1}};

// Count islands (DFS flood fill)
void sink(char[][] g, int r, int c) {
    if (r < 0 || c < 0 || r >= g.length || c >= g[0].length || g[r][c] != '1') return;
    g[r][c] = '0';                                  // mark visited
    for (int[] d : DIRS) sink(g, r + d[0], c + d[1]);
}

// Multi-source BFS (e.g., rotting oranges)
Queue<int[]> q = new ArrayDeque<>();
for (int r = 0; r < R; r++) for (int c = 0; c < C; c++)
    if (grid[r][c] == 2) q.offer(new int[]{r, c});
int minutes = 0;
while (!q.isEmpty()) {
    int sz = q.size();
    for (int i = 0; i < sz; i++) {
        int[] p = q.poll();
        for (int[] d : DIRS) {
            int nr = p[0] + d[0], nc = p[1] + d[1];
            if (nr >= 0 && nc >= 0 && nr < R && nc < C && grid[nr][nc] == 1) {
                grid[nr][nc] = 2;
                q.offer(new int[]{nr, nc});
            }
        }
    }
    if (!q.isEmpty()) minutes++;
}
```

## Complexity
Time O(R·C), space O(R·C) worst case for the queue or recursion.

## Pitfalls
- Bounds check before indexing.
- DFS on a large grid can overflow the stack; use an explicit stack or BFS.
- Mark visited when enqueuing, not when dequeuing.
- Use `int[]` pairs in a queue; for hashing, encode as `r * C + c`.

## Recall
<details><summary>Answer</summary>

Why does multi-source BFS need all sources in the queue at the start? So every cell's distance is measured from its nearest source, and the BFS levels expand together.
</details>
