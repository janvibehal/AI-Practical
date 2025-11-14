from collections import deque

def water_jug(cap1, cap2, target):
    start = (0,0)
    q = deque([(start, [])])
    seen = {start}
    while q:
        (x,y), path = q.popleft()
        if x==target or y==target:
            return path + [(x,y)]
        states = []
        # fill jug1
        states.append((cap1, y))
        # fill jug2
        states.append((x, cap2))
        # empty jug1
        states.append((0, y))
        # empty jug2
        states.append((x, 0))
        # pour jug1 -> jug2
        pour = min(x, cap2-y)
        states.append((x-pour, y+pour))
        # pour jug2 -> jug1
        pour = min(y, cap1-x)
        states.append((x+pour, y-pour))

        for st in states:
            if st not in seen:
                seen.add(st)
                q.append((st, path+[(x,y)]))
    return None

cap1, cap2, target = 4, 3, 2
sol = water_jug(cap1, cap2, target)
if sol:
    print("Solution path:")
    for s in sol:
        print(s)
else:
    print("No solution")
