import random


def heuristic(board):
    attacks = 0
    n = len(board)
    for i in range(n):
        for j in range(i + 1, n):
            if board[i] == board[j] or abs(board[i] - board[j]) == abs(i - j):
                attacks += 1
    return attacks


def hill_climbing(n=8):
    current = [random.randint(0, n - 1) for _ in range(n)]
    while True:
        current_h = heuristic(current)
        if current_h == 0:
            return current, current_h

        best_neighbor = None
        best_h = current_h

        for col in range(n):
            for row in range(n):
                if current[col] != row:
                    neighbor = list(current)
                    neighbor[col] = row
                    h = heuristic(neighbor)
                    if h < best_h:
                        best_h = h
                        best_neighbor = neighbor

        if best_neighbor is None:
            # Reached a local optimum
            return current, current_h
        current = best_neighbor


if __name__ == "__main__":
    state, conflicts = hill_climbing(8)
    print("Final Board (row index per column):", state)
    print("Remaining Conflicts:", conflicts)
