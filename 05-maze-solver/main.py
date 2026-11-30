from collections import deque

# '#' = wall, '.' = open cell, 'S' = start, 'E' = exit
MAZE = [
    "S........#",
    "....#.....",
    ".#..#.....",
    "#.....#...",
    "......##.#",
    ".#........",
    "....#..##E",
]

DIRECTIONS = [(-1, 0), (1, 0), (0, -1), (0, 1)]  # up, down, left, right


def find(maze, symbol):
    for r, row in enumerate(maze):
        for c, cell in enumerate(row):
            if cell == symbol:
                return (r, c)


def neighbors(maze, cell):
    r, c = cell
    for dr, dc in DIRECTIONS:
        nr, nc = r + dr, c + dc
        if 0 <= nr < len(maze) and 0 <= nc < len(maze[0]) and maze[nr][nc] != "#":
            yield (nr, nc)


def build_path(parent, end):
    """Walk back from the exit to the start using the parent links."""
    path = []
    while end is not None:
        path.append(end)
        end = parent[end]
    path.reverse()
    return path


def bfs(maze):
    """Breadth-first search: explores level by level, so the first time we
    reach the exit it is through the SHORTEST path. Uses a queue."""
    start, end = find(maze, "S"), find(maze, "E")
    parent = {start: None}
    queue = deque([start])
    while queue:
        cell = queue.popleft()
        if cell == end:
            return build_path(parent, end)
        for nxt in neighbors(maze, cell):
            if nxt not in parent:
                parent[nxt] = cell
                queue.append(nxt)
    return None


def dfs(maze):
    """Depth-first search: goes as deep as possible, then backtracks.
    Finds A path, not necessarily the shortest. Uses a stack."""
    start, end = find(maze, "S"), find(maze, "E")
    parent = {start: None}
    stack = [start]
    while stack:
        cell = stack.pop()
        if cell == end:
            return build_path(parent, end)
        for nxt in neighbors(maze, cell):
            if nxt not in parent:
                parent[nxt] = cell
                stack.append(nxt)
    return None


def draw(maze, path):
    grid = [list(row) for row in maze]
    for r, c in path[1:-1]:
        grid[r][c] = "*"
    return "\n".join("".join(row) for row in grid)


if __name__ == "__main__":
    print("Maze:")
    print("\n".join(MAZE))

    bfs_path = bfs(MAZE)
    print(f"\nBFS (shortest path): {len(bfs_path) - 1} steps")
    print(draw(MAZE, bfs_path))

    dfs_path = dfs(MAZE)
    print(f"\nDFS (any path): {len(dfs_path) - 1} steps")
    print(draw(MAZE, dfs_path))
