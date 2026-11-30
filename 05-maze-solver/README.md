# Maze Solver (BFS vs DFS)

## Problem
Given a grid maze with a start `S` and an exit `E`, find a path from `S` to `E` without crossing walls (`#`). Solve it with two graph-search algorithms and compare them.

## Idea
A maze is a **graph**: every open cell is a node, and two cells are connected if they are neighbors (up, down, left, right). Solving the maze means finding a path between two nodes.

| | BFS (Breadth-First Search) | DFS (Depth-First Search) |
|---|---|---|
| Data structure | Queue (first in, first out) | Stack (last in, first out) |
| How it explores | Level by level, in all directions at once | One direction as deep as possible, then backtracks |
| Path found | **Shortest** path | **Any** path |
| Analogy | Ink spreading out from the start | Someone walking one corridor to the end |

## Why BFS finds the shortest path
BFS visits every cell at distance 1, then every cell at distance 2, and so on. So the first time it reaches the exit, no shorter route can exist.

## How the path is recovered
Each time a cell is discovered, we record **which cell we came from** (`parent`). When the exit is reached, we follow the parent links back to `S` and reverse them.

## Complexity
For a grid with `V` open cells (and up to 4 neighbors each):

| Algorithm | Time | Space |
|-----------|------|-------|
| BFS | O(V) | O(V) |
| DFS | O(V) | O(V) |

Both visit each cell at most once. The difference is the **quality of the path**, not the speed.

## Run
```bash
python main.py
```
Only the standard library is used.

## Output
`*` marks the path.

```
Maze:
S........#
....#.....
.#..#.....
#.....#...
......##.#
.#........
....#..##E

BFS (shortest path): 15 steps
S........#
***.#.....
.#*.#.....
#.*...#...
..*...##.#
.#********
....#..##E

DFS (any path): 37 steps
S********#
....#...**
.#..#***.*
#*****#***
**....##.#
*#.*******
****#..##E
```
Both reach the exit, but DFS wandered through a path 22 steps longer than the best one.

## What I learned
- A grid maze is just a graph in disguise.
- A queue gives BFS and a stack gives DFS, and that one change decides whether the path is shortest.
- The `parent` dictionary is how we rebuild the actual path, not just know that one exists.
