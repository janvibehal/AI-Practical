# Generate all permutations of a list (no itertools)
def generate_permutations(arr):
    result = []
    used = [False] * len(arr)
    current = []

    def backtrack():
        if len(current) == len(arr):
            result.append(current.copy())
            return
        for i in range(len(arr)):
            if not used[i]:
                used[i] = True
                current.append(arr[i])
                backtrack()
                current.pop()
                used[i] = False

    backtrack()
    return result


# TSP brute-force
def tsp_bruteforce(dist):
    n = len(dist)
    nodes = list(range(n))

    # we fix starting node = 0 to avoid duplicate cycles
    remaining = nodes[1:]

    perms = generate_permutations(remaining)

    best_cost = 999999999
    best_path = None

    for p in perms:
        path = [0] + p + [0]     # round trip
        cost = 0

        # calculate path cost
        valid = True
        for i in range(len(path) - 1):
            c = dist[path[i]][path[i+1]]
            if c == 0:
                valid = False
                break
            cost += c

        if valid and cost < best_cost:
            best_cost = cost
            best_path = path

    return best_cost, best_path


# Example distance matrix (edit as needed)
dist_matrix = [
    [0, 10, 15, 20],
    [10, 0, 35, 25],
    [15, 35, 0, 30],
    [20, 25, 30, 0]
]

cost, path = tsp_bruteforce(dist_matrix)

print("Best Cost:", cost)
print("Best Path:", path)
