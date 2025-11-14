# Check winner
def check_winner(board):
    wins = [
        (0,1,2),(3,4,5),(6,7,8),
        (0,3,6),(1,4,7),(2,5,8),
        (0,4,8),(2,4,6)
    ]

    for a,b,c in wins:
        if board[a] == board[b] == board[c] and board[a] != ' ':
            return board[a]

    if ' ' not in board:
        return "Draw"

    return None


# Alpha-beta minimax
def alphabeta(board, player, alpha, beta):
    result = check_winner(board)

    if result == "X": return 1
    if result == "O": return -1
    if result == "Draw": return 0

    if player == "X":      # Maximizing player
        best = -999
        for i in range(9):
            if board[i] == ' ':
                board[i] = 'X'
                val = alphabeta(board, "O", alpha, beta)
                board[i] = ' '
                best = max(best, val)
                alpha = max(alpha, best)
                if beta <= alpha:
                    break
        return best

    else:                  # Minimizing player (O)
        best = 999
        for i in range(9):
            if board[i] == ' ':
                board[i] = 'O'
                val = alphabeta(board, "X", alpha, beta)
                board[i] = ' '
                best = min(best, val)
                beta = min(beta, best)
                if beta <= alpha:
                    break
        return best


# Find best move for 'O' (machine)
def best_move(board):
    best_val = 999
    move = -1

    for i in range(9):
        if board[i] == ' ':
            board[i] = 'O'
            val = alphabeta(board, "X", -999, 999)
            board[i] = ' '
            if val < best_val:
                best_val = val
                move = i

    return move


# Example usage
board = [' '] * 9
board[0] = 'X'   # sample human move

m = best_move(board)
print("Machine chooses position:", m+1)
