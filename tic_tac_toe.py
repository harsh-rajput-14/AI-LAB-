import math

def print_board(b):
    for i in range(0, 9, 3):
        print(f" {b[i]} | {b[i+1]} | {b[i+2]} ")
        if i < 6:
            print("---+---+---")
    print()

def check_winner(b, player):
    wins = [(0,1,2), (3,4,5), (6,7,8), (0,3,6), (1,4,7), (2,5,8), (0,4,8), (2,4,6)]
    return any(b[x] == b[y] == b[z] == player for x, y, z in wins)

def minimax(b, is_max):
    if check_winner(b, "O"): return 1
    if check_winner(b, "X"): return -1
    if " " not in b: return 0

    best = -math.inf if is_max else math.inf
    for i in range(9):
        if b[i] == " ":
            b[i] = "O" if is_max else "X"
            score = minimax(b, not is_max)
            b[i] = " "
            best = max(best, score) if is_max else min(best, score)
    return best

def best_move(b):
    best_score, move = -math.inf, -1
    for i in range(9):
        if b[i] == " ":
            b[i] = "O"
            score = minimax(b, False)
            b[i] = " "
            if score > best_score:
                best_score, move = score, i
    return move

board = [" "] * 9
print("Positions: 0-8 (top-left to bottom-right)")

while True:
    print_board(board)
    pos = int(input("Your move (0-8): "))
    if board[pos] != " ":
        print("Invalid move! Try again.")
        continue
    board[pos] = "X"
    if check_winner(board, "X"):
        print_board(board); print("You win!"); break
    if " " not in board:
        print_board(board); print("Draw!"); break

    board[best_move(board)] = "O"
    if check_winner(board, "O"):
        print_board(board); print("AI wins!"); break
