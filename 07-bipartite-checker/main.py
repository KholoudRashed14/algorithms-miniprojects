from collections import deque


def build_graph(people, conflicts):
    """Adjacency list: each person -> list of people they cannot share a team with."""
    graph = {p: [] for p in people}
    for a, b in conflicts:
        graph[a].append(b)
        graph[b].append(a)
    return graph


def odd_cycle(parent, depth, u, v):
    """u and v are connected and got the same color, so the two paths from them
    up to their common ancestor, plus the edge u-v, form an odd cycle."""
    left, right = [u], [v]
    while u != v:
        if depth[u] >= depth[v]:
            u = parent[u]
            left.append(u)
        else:
            v = parent[v]
            right.append(v)
    # 'left' ends at the common ancestor, 'right' also ends there (drop the duplicate)
    return left + right[-2::-1]


def check_bipartite(graph):
    """BFS coloring. Returns (True, color) if the graph can be split into two teams,
    or (False, cycle) where cycle is an odd cycle that makes it impossible."""
    color = {}
    parent = {}
    depth = {}

    for start in graph:                      # the graph may have several separate groups
        if start in color:
            continue
        color[start], parent[start], depth[start] = 0, None, 0
        queue = deque([start])

        while queue:
            u = queue.popleft()
            for v in graph[u]:
                if v not in color:
                    color[v] = 1 - color[u]  # opposite team
                    parent[v] = u
                    depth[v] = depth[u] + 1
                    queue.append(v)
                elif color[v] == color[u]:   # conflict inside one team
                    return False, odd_cycle(parent, depth, u, v)

    return True, color


def report(title, people, conflicts):
    print(title)
    print("  Conflicts:", ", ".join(f"{a}-{b}" for a, b in conflicts))
    ok, result = check_bipartite(build_graph(people, conflicts))
    if ok:
        team0 = [p for p in people if result[p] == 0]
        team1 = [p for p in people if result[p] == 1]
        print("  Result: possible")
        print("  Team A:", ", ".join(team0))
        print("  Team B:", ", ".join(team1))
    else:
        cycle = result
        print("  Result: impossible")
        print("  Odd cycle:", " -> ".join(cycle + [cycle[0]]), f"({len(cycle)} people)")


if __name__ == "__main__":
    people = ["Ahmed", "Sara", "Omar", "Mona", "Karim", "Laila", "Youssef"]

    report("Case 1:", people, [
        ("Ahmed", "Sara"), ("Ahmed", "Mona"), ("Omar", "Sara"),
        ("Omar", "Mona"), ("Karim", "Laila"),
    ])

    print()
    report("Case 2:", people, [
        ("Ahmed", "Sara"), ("Sara", "Omar"), ("Omar", "Ahmed"),
        ("Karim", "Laila"),
    ])
