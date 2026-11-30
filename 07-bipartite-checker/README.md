# Bipartite Checker (BFS Coloring)

## Problem
A group of people must be split into **two teams**. Some pairs have a conflict and **cannot be on the same team**. Is a valid split possible? If not, why?

## Idea
Model the problem as a **graph**: each person is a node, and each conflict is an edge between two people. Splitting into two valid teams is the same as coloring the nodes with **two colors** so that every edge connects two different colors. A graph that allows this is called **bipartite**.

## Algorithm (BFS coloring)
1. Pick a person and give them color 0.
2. Every person in conflict with them must get the **opposite** color, so color those neighbors 1.
3. Continue with BFS, always giving a new person the opposite color of the person who reached them.
4. If we meet an already-colored neighbor with the **same color** as the current person, two conflicting people ended up on the same team. A valid split is **impossible**.
5. Repeat from every uncolored person, because the graph can be made of several separate groups.

## Why it fails: odd cycles
A graph is bipartite **if and only if it has no odd cycle**. Three people who all have conflicts with each other (a triangle) can never be split into two teams: whichever team the third person joins, they conflict with someone there.

When the check fails, the program also prints that odd cycle. It is rebuilt using the `parent` and `depth` of each node: the two paths from the conflicting pair up to their common ancestor, plus the edge between them, form the cycle.

## Complexity
For `V` people and `E` conflicts:

| | Time | Space |
|---|------|-------|
| BFS coloring | O(V + E) | O(V) |

Each person and each conflict is looked at a constant number of times.

## Run
```bash
python main.py
```
Only the standard library is used.

## Output
```
Case 1:
  Conflicts: Ahmed-Sara, Ahmed-Mona, Omar-Sara, Omar-Mona, Karim-Laila
  Result: possible
  Team A: Ahmed, Omar, Karim, Youssef
  Team B: Sara, Mona, Laila

Case 2:
  Conflicts: Ahmed-Sara, Sara-Omar, Omar-Ahmed, Karim-Laila
  Result: impossible
  Odd cycle: Sara -> Ahmed -> Omar -> Sara (3 people)
```
In case 2, Ahmed, Sara and Omar all conflict with each other, so no valid split exists. Youssef has no conflicts, so he can join any team.

## What I learned
- "Split into two groups with no conflicts" is the same problem as two-coloring a graph.
- A graph is bipartite exactly when it has no odd cycle.
- BFS is a natural fit because it alternates colors level by level.
- A failed check is more useful when it explains itself, so the program returns the odd cycle as proof.
