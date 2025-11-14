def dfs(graph, start):
    visited = set()
    stack = [start]
    order = []
    while stack:
        node = stack.pop()
        if node not in visited:
            visited.add(node)
            order.append(node)
            # push neighbors in reverse to maintain typical order
            for neigh in reversed(graph.get(node, [])):
                if neigh not in visited:
                    stack.append(neigh)
    return order

G = {'A':['B','C'],'B':['D','E'],'C':['F'],'D':[],'E':['F'],'F':[]}

print("\n DFS order:", dfs(G,'A'))
