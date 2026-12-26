# Missionaries and Cannibals Problem

from collections import deque

# State format: (missionaries on left, cannibals on left, boat)
# Boat: 0 = Left, 1 = Right
start = (3, 3, 0)
goal = (0, 0, 1)

# Production rules
moves = [(1, 0), (2, 0), (0, 1), (0, 2), (1, 1)]


# State validation
def is_valid(m, c):
    if not (0 <= m <= 3 and 0 <= c <= 3):
        return False

    mr, cr = 3 - m, 3 - c

    if m > 0 and c > m:
        return False

    if mr > 0 and cr > mr:
        return False

    return True


# Successor function
def successor(state):
    m, c, boat = state
    states = []

    for dm, dc in moves:
        if boat == 0:
            new = (m - dm, c - dc, 1)
        else:
            new = (m + dm, c + dc, 0)

        if is_valid(new[0], new[1]):
            states.append(new)

    return states


# Breadth First Search
def bfs():
    queue = deque([(start, [start])])
    visited = {start}

    while queue:
        state, path = queue.popleft()

        if state == goal:
            return path

        for new_state in successor(state):
            if new_state not in visited:
                visited.add(new_state)
                queue.append((new_state, path + [new_state]))

    return None


# Main program
solution = bfs()

print("MISSIONARIES AND CANNIBALS PROBLEM")
print("=" * 65)
print(f"{'Step':<8}{'Left Bank':<18}{'Right Bank':<18}Boat")
print("-" * 65)

if solution is not None:
    for i, (m, c, boat) in enumerate(solution):
        left = f"M={m}, C={c}"
        right = f"M={3 - m}, C={3 - c}"
        side = "Left" if boat == 0 else "Right"

        print(f"{i:<8}{left:<18}{right:<18}{side}")

    print("-" * 65)
    print("Total moves:", len(solution) - 1)
    print("Goal reached successfully!")
else:
    print("No solution found.")
