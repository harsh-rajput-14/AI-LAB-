import math
import random


def heuristic(board):
    attacks = 0
    n = len(board)
    for i in range(n):
        for j in range(i + 1, n):
            if board[i] == board[j] or abs(board[i] - board[j]) == abs(i - j):
                attacks += 1
    return attacks


def simulated_annealing(n=8, temp=100.0, cooling_rate=0.99, min_temp=0.001):
    current = [random.randint(0, n - 1) for _ in range(n)]
    current_h = heuristic(current)

    while temp > min_temp and current_h > 0:
        neighbor = list(current)
        col = random.randint(0, n - 1)
        neighbor[col] = random.randint(0, n - 1)
        neighbor_h = heuristic(neighbor)

        delta_e = current_h - neighbor_h  # Positive delta means improvement
        if delta_e > 0 or random.random() < math.exp(delta_e / temp):
            current, current_h = neighbor, neighbor_h

        temp *= cooling_rate

    return current, current_h


if __name__ == "__main__":
    solution, conflicts = simulated_annealing(8)
    print("Solution Board:", solution)
    print("Remaining Conflicts:", conflicts)
