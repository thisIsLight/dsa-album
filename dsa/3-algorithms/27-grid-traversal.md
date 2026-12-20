# 27 Grid Traversal
Status: `new`
Tags: grid, graph, traversal
Group: Graphs > Traversal
Book ref: ch. 12.1–12.3 (applied to grids)
Java tool: [Queue](../1-java-toolkit/09-queue.md), [Arrays](../1-java-toolkit/01-arrays.md)

## Objectives
- **Objective 1: count connected regions** (islands, lakes) with DFS or BFS from each unvisited cell.
- **Objective 2: shortest path through a grid** with walls, by BFS level.
- **Objective 3: time for a spread from many sources**, with multi-source BFS.
- **Objective 4: regions touching the border**: flood from the border first, then count what is left.

| # | Problem | Objective |
|---|---|---|
| 1 | Number of Islands (200) | 1 |
| 2 | Shortest Path in Binary Matrix (1091) | 2 |
| 3 | Rotting Oranges (994) | 3 |
| 4 | Surrounded Regions (130) | 4 |

## Idea
A grid is a graph where each cell is a node and neighbouring cells are edges. Every graph traversal idea carries over: flood fill is DFS, shortest paths are BFS, and spread from many sources is a multi-source BFS. The only grid-specific work is computing neighbours and checking bounds.

## Real-life usage
- Image processing: flood fill to recolour a connected region, or count separate objects.
- Maze and robot navigation: the fewest moves from start to goal on a map with walls.
- Epidemic or fire spread: the time for an infection to reach every cell.
- Terrain analysis: which regions touch the edge of a map, such as coastal areas.

## Why it works
Each traversal visits a cell only once, and every reachable cell is found from some source. BFS levels equal the number of moves, so the first arrival at a cell is its shortest distance. Multi-source BFS starts all sources at time zero, so each cell gets the distance to its nearest source.

## Limits
- Recursive DFS on a large open grid overflows the stack. Use an explicit stack or BFS.
- Diagonal moves change the neighbour set and the answer for shortest paths.
- Large grids use O(rows × columns) memory for visited marks.

## Complexity
| Item | Cost |
|---|---|
| Time | O(R · C) |
| Space | O(R · C) worst case for queue or recursion |

## Implementation
```java
static final int[][] DIRS = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};

// Count islands with an explicit stack (flood fill by sinking land)
static int numIslands(char[][] g) {
    int count = 0;
    for (int r = 0; r < g.length; r++)
        for (int c = 0; c < g[0].length; c++)
            if (g[r][c] == '1') {
                count++;
                Deque<int[]> st = new ArrayDeque<>();
                st.push(new int[]{r, c});
                g[r][c] = '0';
                while (!st.isEmpty()) {
                    int[] p = st.pop();
                    for (int[] d : DIRS) {
                        int nr = p[0] + d[0], nc = p[1] + d[1];
                        if (nr >= 0 && nc >= 0 && nr < g.length && nc < g[0].length && g[nr][nc] == '1') {
                            g[nr][nc] = '0';
                            st.push(new int[]{nr, nc});
                        }
                    }
                }
            }
    return count;
}

// Multi-source BFS: minutes until every fresh orange rots, or -1
static int rottingOranges(int[][] grid) {
    int R = grid.length, C = grid[0].length, fresh = 0;
    Queue<int[]> q = new ArrayDeque<>();
    for (int r = 0; r < R; r++)
        for (int c = 0; c < C; c++) {
            if (grid[r][c] == 2) q.offer(new int[]{r, c});
            else if (grid[r][c] == 1) fresh++;
        }
    int minutes = 0;
    while (!q.isEmpty() && fresh > 0) {
        int sz = q.size();
        for (int i = 0; i < sz; i++) {
            int[] p = q.poll();
            for (int[] d : DIRS) {
                int nr = p[0] + d[0], nc = p[1] + d[1];
                if (nr >= 0 && nc >= 0 && nr < R && nc < C && grid[nr][nc] == 1) {
                    grid[nr][nc] = 2;
                    fresh--;
                    q.offer(new int[]{nr, nc});
                }
            }
        }
        minutes++;
    }
    return fresh == 0 ? minutes : -1;
}
```

## Variants
| Variant | Change | When to use |
|---|---|---|
| Diagonal moves | eight directions | king-style movement |
| Shortest path with walls | BFS from start, stop at goal | maze routing |
| Border-connected regions | flood from border cells first | Surrounded Regions |
| Visited as a set of codes | encode cell as `r * C + c` | memory-light visited marks |

## Pitfalls
- Check bounds before indexing.
- Mark visited when enqueuing (BFS) or pushing (stack), not later, or cells are queued repeatedly.
- DFS on a large grid can overflow the stack; use an explicit stack.
- A rotting-oranges answer must check that no fresh orange remains.

## Recall
<details><summary>Answer</summary>

Why does multi-source BFS need all sources in the queue at the start? So each cell's distance is measured from its nearest source, and all sources spread together level by level.
</details>
