# Simple queue implementation
class Queue:
    def __init__(self):
        self.q = []

    def enqueue(self, item):
        self.q.append(item)

    def dequeue(self):
        return self.q.pop(0)

    def empty(self):
        return len(self.q) == 0


# State format:
# (monkey_pos, box_pos, banana_pos, monkey_on_box)
# positions: "A", "B", "C"
# monkey_on_box = True or False

def get_states(state):
    m, b, banana, onbox = state
    new_states = []

    positions = ["A", "B", "C"]

    # If monkey is NOT on box:
    if not onbox:
        # Move monkey to any other position
        for p in positions:
            if p != m:
                new_states.append((p, b, banana, False))

        # Push box if monkey is at box
        if m == b:
            for p in positions:
                if p != b:
                    new_states.append((p, p, banana, False))

        # Climb on box (only if monkey at box)
        if m == b:
            new_states.append((m, b, banana, True))

    else:
        # Monkey on box → move both together
        for p in positions:
            if p != m:
                new_states.append((p, p, banana, True))

        # Climb down
        new_states.append((m, b, banana, False))

    return new_states


def solve_monkey_banana(start_state):
    q = Queue()
    q.enqueue((start_state, []))
    visited = []

    while not q.empty():
        state, path = q.dequeue()

        if state in visited:
            continue
        visited.append(state)

        m, b, banana, onbox = state

        # Goal: monkey ON box AND box under banana
        if onbox and b == banana and m == b:
            path.append(state)
            return path

        for ns in get_states(state):
            q.enqueue((ns, path + [state]))

    return None


# Example starting positions:
start = ("A", "B", "C", False)

solution = solve_monkey_banana(start)

if solution:
    print("Solution Path:")
    for step in solution:
        print(step)
else:
    print("No solution found.")
