import heapq

GOAL = ((1, 2, 3), (4, 5, 6), (7, 8, 0))


def manhattan_distance(state):
    dist = 0
    for r in range(3):
        for c in range(3):
            val = state[r][c]
            if val != 0:
                gr, gc = divmod(val - 1, 3)
                dist += abs(r - gr) + abs(c - gc)
    return dist


def get_neighbors(state):
    neighbors = []
    r, c = next((r, c) for r in range(3) for c in range(3) if state[r][c] == 0)
    for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        nr, nc = r + dr, c + dc
        if 0 <= nr < 3 and 0 <= nc < 3:
            grid = [list(row) for row in state]
            grid[r][c], grid[nr][nc] = grid[nr][nc], grid[r][c]
            neighbors.append(tuple(tuple(row) for row in grid))
    return neighbors


def a_star(start):
    pq = [(manhattan_distance(start), 0, start, [start])]
    visited = set()

    while pq:
        f, g, current, path = heapq.heappop(pq)
        if current == GOAL:
            return path
        if current in visited:
            continue
        visited.add(current)

        for nxt in get_neighbors(current):
            if nxt not in visited:
                new_g = g + 1
                heapq.heappush(
                    pq, (new_g + manhattan_distance(nxt), new_g, nxt, path + [nxt])
                )
    return None


if __name__ == "__main__":
    initial_state = ((1, 2, 3), (4, 0, 6), (7, 5, 8))
    solution = a_star(initial_state)
    print(f"Solved in {len(solution) - 1} moves:")
    for step in solution:
        for row in step:
            print(row)
        print("---")
