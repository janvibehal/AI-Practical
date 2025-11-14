bstate = [' '] * 9

def print_board(b, current):
    print("\n==============================")
    print("Current turn:", "Player (X)" if current == 'X' else "Machine (O)")
    print("==============================")

    print(f" {b[0]} | {b[1]} | {b[2]} ")
    print("---+---+---")
    print(f" {b[3]} | {b[4]} | {b[5]} ")
    print("---+---+---")
    print(f" {b[6]} | {b[7]} | {b[8]} ")

def check_winner(b):
    wins = [(0,1,2),(3,4,5),(6,7,8),
            (0,3,6),(1,4,7),(2,5,8),
            (0,4,8),(2,4,6)]

    for a,c,d in wins:
        if b[a] == b[c] == b[d] and b[a] != ' ':
            return b[a]

    if ' ' not in b:
        return "Draw"

    return None

def human_move(symbol):
    while True:
        try:
            pos = int(input(f"Player {symbol}, enter position (1-9): ")) - 1
            if 0 <= pos < 9 and bstate[pos] == ' ':
                bstate[pos] = symbol
                break
            print("Invalid move.")
        except:
            print("Invalid input.")

def ai_move(symbol):
    for i in range(9):
        if bstate[i] == ' ':
            bstate[i] = symbol
            return

# Game loop
bstate = [' '] * 9
current = 'X'

while True:
    print_board(bstate, current)

    if current == 'X':
        human_move('X')
    else:
        ai_move('O')

    result = check_winner(bstate)
    if result:
        print_board(bstate, current)
        print("Winner:", result)
        break

    current = 'O' if current == 'X' else 'X'
