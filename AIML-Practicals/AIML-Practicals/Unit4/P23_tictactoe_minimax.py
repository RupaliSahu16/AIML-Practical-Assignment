"""Practical 23: Tic-Tac-Toe with Min-Max. You are X, computer is O."""
WINS = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]

def winner(b):
    for i, j, k in WINS:
        if b[i] != " " and b[i] == b[j] == b[k]:
            return b[i]
    return None

def minimax(b, player):
    w = winner(b)
    if w:
        return (1 if w == "O" else -1), None
    if " " not in b:
        return 0, None
    results = []
    for i in range(9):
        if b[i] == " ":
            b[i] = player
            results.append((minimax(b, "X" if player == "O" else "O")[0], i))
            b[i] = " "
    return (max if player == "O" else min)(results)

def show(b):
    for r in range(0, 9, 3):
        print(" | ".join(b[i] if b[i] != " " else str(i + 1) for i in range(r, r + 3)))
    print()

def play():
    board = [" "] * 9
    while not winner(board) and " " in board:
        show(board)
        move = input("Your move (1-9): ")
        if not (move.isdecimal() and 1 <= int(move) <= 9 and board[int(move)-1] == " "):
            print("Invalid move")
            continue
        board[int(move) - 1] = "X"
        if not winner(board) and " " in board:
            board[minimax(board, "O")[1]] = "O"
    show(board)
    print(f"{winner(board)} wins" if winner(board) else "Draw")

if __name__ == "__main__":
    play()
