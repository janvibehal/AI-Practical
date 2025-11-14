def astar(graph, start, goal, heuristic):
    open_set = [start]
    came_from = {}

    g = {node: float('inf') for node in graph}
    g[start] = 0

    f = {node: float('inf') for node in graph}
    f[start] = heuristic[start]

    while open_set:
        # pick the node with smallest f-score
        current = min(open_set, key=lambda x: f[x])

        if current == goal:
            # reconstruct path
            path = []
            while current in came_from:
                path.append(current)
                current = came_from[current]
            path.append(start)
            path.reverse()
            return path

        open_set.remove(current)

        for neighbor, cost in graph[current]:
            temp_g = g[current] + cost

            if temp_g < g[neighbor]:
                came_from[neighbor] = current
                g[neighbor] = temp_g
                f[neighbor] = temp_g + heuristic[neighbor]

                if neighbor not in open_set:
                    open_set.append(neighbor)

    return None
graph = {
    'A': [('B', 1), ('C', 4)],
    'B': [('D', 2), ('E', 5)],
    'C': [('F', 3)],
    'D': [('G', 1)],
    'E': [('G', 2)],
    'F': [('G', 5)],
    'G': []
}

heuristic = {
    'A': 7,
    'B': 6,
    'C': 4,
    'D': 2,
    'E': 3,
    'F': 5,
    'G': 0
}

path = astar(graph, 'A', 'G', heuristic)
print("Path:", path)
