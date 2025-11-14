import heapq

goal = (1,2,3,4,5,6,7,8,0)

def manhattan(state):
    dist = 0
    for i, val in enumerate(state):
        if val == 0:
            continue
        goal_i = val - 1
        dist += abs(goal_i//3 - i//3) + abs(goal_i%3 - i%3)
    return dist

def get_neighbors(state):
    s = list(state)
    i = s.index(0)
    moves = []
    r, c = i // 3, i % 3
    directions = [(-1,0),(1,0),(0,-1),(0,1)]

    for dr, dc in directions:
        nr, nc = r + dr, c + dc
        if 0 <= nr < 3 and 0 <= nc < 3:
            j = nr * 3 + nc
            new_state = s.copy()
            new_state[i], new_state[j] = new_state[j], new_state[i]
            moves.append(tuple(new_state))
    return moves

def solve_puzzle(start):
    pq = []
    heapq.heappush(pq, (manhattan(start), start))
    visited = {start: None}
    cost = {start: 0}

    while pq:
        _, current = heapq.heappop(pq)

        if current == goal:
            path = []
            while current is not None:
                path.append(current)
                current = visited[current]
            return path[::-1]

        for nbr in get_neighbors(current):
            new_cost = cost[current] + 1
            if nbr not in cost or new_cost < cost[nbr]:
                cost[nbr] = new_cost
                visited[nbr] = current
                heapq.heappush(pq, (new_cost + manhattan(nbr), nbr))

    return None

# Example usage (you can change this start state)
start_state = (1,2,3,4,5,6,0,7,8)
solution = solve_puzzle(start_state)

if solution:
    print("Solution found in", len(solution)-1, "moves")
    for step in solution:
        print(step)
else:
    print("No solution exists.")
