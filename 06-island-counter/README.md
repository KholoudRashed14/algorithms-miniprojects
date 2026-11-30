# Island Counter (DFS / BFS Flood Fill)

## Problem
Given a map made of land (`1`) and water (`0`), count how many **islands** there are. An island is a group of land cells connected **horizontally or vertically** (diagonals do not count).

## Idea
A grid is a **graph**: every land cell is a node, connected to its up, down, left and right neighbors if they are also land. An island is simply a **connected component** of this graph.

Think of pouring paint on a land cell. The paint spreads to every connected land cell and stops at water. One pour = one island.

## Algorithm
1. Scan the grid cell by cell.
2. When we find land that has **not been visited**, it belongs to a new island:
   - increase the island counter,
   - run a **flood fill** from that cell to visit and mark every connected land cell.
3. Marked cells are skipped later, so no island is counted twice.

## DFS vs BFS flood fill
| | DFS | BFS |
|---|---|---|
| Uses | Recursion (the call stack) | A queue |
| Order | Goes deep in one direction first | Spreads out layer by layer |
| Result | Same islands | Same islands |

Both visit each cell once, so the answer is identical. Only the visiting order differs.

> Note: very large grids can hit Python's recursion limit with recursive DFS. In that case BFS (or an explicit stack) is the safer choice.

## Complexity
For a grid with `R` rows and `C` columns:

| | Time | Space |
|---|------|-------|
| Count islands | O(R * C) | O(R * C) |

Every cell is visited at most once during the scan and at most once during a fill.

## Run
```bash
python main.py
```
Only the standard library is used.

## Output
Each island gets its own letter. Water is shown as `.`

```
Map (1 = land, 0 = water):
11000011
11000001
00100000
00011000
10001000
10000011

DFS found 6 islands
AA....BB
AA.....B
..C.....
...DD...
E...D...
E.....FF
  Island A: 4 cells
  Island B: 3 cells
  Island C: 1 cells
  Island D: 3 cells
  Island E: 2 cells
  Island F: 2 cells
  Largest island: 4 cells

BFS found 6 islands (same answer: True)
```
Islands `C` and `D` touch only at a corner, so they count as separate islands.

## What I learned
- Counting islands is the same as counting connected components in a graph.
- Marking cells as visited is what prevents counting the same island twice.
- DFS and BFS can both solve it; the choice depends on grid size and recursion limits.
