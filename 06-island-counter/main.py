from collections import deque

# '1' = land, '0' = water
GRID = [
    "11000011",
    "11000001",
    "00100000",
    "00011000",
    "10001000",
    "10000011",
]

DIRECTIONS = [(-1, 0), (1, 0), (0, -1), (0, 1)]  # up, down, left, right


def dfs_fill(grid, visited, r, c, island_id, labels):
    """Flood fill with DFS (recursion): mark this land cell, then
    spread to every connected land cell."""
    if not (0 <= r < len(grid) and 0 <= c < len(grid[0])):
        return 0
    if grid[r][c] != "1" or visited[r][c]:
        return 0
    visited[r][c] = True
    labels[r][c] = island_id
    size = 1
    for dr, dc in DIRECTIONS:
        size += dfs_fill(grid, visited, r + dr, c + dc, island_id, labels)
    return size


def bfs_fill(grid, visited, r, c, island_id, labels):
    """Flood fill with BFS (queue): same result, different order."""
    visited[r][c] = True
    labels[r][c] = island_id
    queue = deque([(r, c)])
    size = 0
    while queue:
        cr, cc = queue.popleft()
        size += 1
        for dr, dc in DIRECTIONS:
            nr, nc = cr + dr, cc + dc
            if (0 <= nr < len(grid) and 0 <= nc < len(grid[0])
                    and grid[nr][nc] == "1" and not visited[nr][nc]):
                visited[nr][nc] = True
                labels[nr][nc] = island_id
                queue.append((nr, nc))
    return size


def count_islands(grid, fill):
    """Scan every cell. Each time we meet unvisited land, that is a NEW island:
    count it and flood-fill it so it is never counted again.
    Returns (number_of_islands, list_of_sizes, labels)."""
    rows, cols = len(grid), len(grid[0])
    visited = [[False] * cols for _ in range(rows)]
    labels = [[None] * cols for _ in range(rows)]
    sizes = []
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "1" and not visited[r][c]:
                sizes.append(fill(grid, visited, r, c, len(sizes), labels))
    return len(sizes), sizes, labels


def draw(grid, labels):
    """Show each island with its own letter (A, B, C, ...). Water is '.'."""
    out = []
    for r in range(len(grid)):
        row = ""
        for c in range(len(grid[0])):
            row += "." if labels[r][c] is None else chr(ord("A") + labels[r][c])
        out.append(row)
    return "\n".join(out)


if __name__ == "__main__":
    print("Map (1 = land, 0 = water):")
    print("\n".join(GRID))

    n, sizes, labels = count_islands(GRID, dfs_fill)
    print(f"\nDFS found {n} islands")
    print(draw(GRID, labels))
    for i, s in enumerate(sizes):
        print(f"  Island {chr(ord('A') + i)}: {s} cells")
    print(f"  Largest island: {max(sizes)} cells")

    n2, sizes2, _ = count_islands(GRID, bfs_fill)
    print(f"\nBFS found {n2} islands (same answer: {sizes == sizes2})")
