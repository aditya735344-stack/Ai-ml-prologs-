# Practical 23: Tic-Tac-Toe using Min-Max (you are X, computer is O)
board = [" "] * 9
WINS = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]

def winner():
    for a, b, c in WINS:
        if board[a] != " " and board[a] == board[b] == board[c]:
            return board[a]
    return None

def show():
    for i in range(0, 9, 3):
        print(" | ".join(board[j] if board[j] != " " else str(j + 1) for j in range(i, i + 3)))
    print()

def minimax(is_max):
    w = winner()
    if w:
        return 1 if w == "O" else -1
    if " " not in board:
        return 0
    scores = []
    for i in range(9):
        if board[i] == " ":
            board[i] = "O" if is_max else "X"
            scores.append(minimax(not is_max))
            board[i] = " "
    return max(scores) if is_max else min(scores)

def best_move():
    best, move = -2, None
    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            score = minimax(False)
            board[i] = " "
            if score > best:
                best, move = score, i
    return move

while True:
    show()
    m = input("Your move (1-9): ")
    if m not in "123456789" or len(m) != 1 or board[int(m) - 1] != " ":
        print("Invalid move")
        continue
    board[int(m) - 1] = "X"
    if winner() or " " not in board:
        break
    board[best_move()] = "O"
    if winner() or " " not in board:
        break

show()
print("Winner:", winner() or "Draw")
