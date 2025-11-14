from collections import deque

def bfs(graph, start):
    visited = set()
    order = []
    q = deque([start])
    visited.add(start)
    while q:
        node = q.popleft()
        order.append(node)
        for neigh in graph.get(node, []):
            if neigh not in visited:
                visited.add(neigh)
                q.append(neigh)
    return order

G = {
        'A': ['B','C'],
        'B': ['D','E'],
        'C': ['F'],
        'D': [], 'E': ['F'], 'F': []
    }
print("BFS order:", bfs(G, 'A'))
