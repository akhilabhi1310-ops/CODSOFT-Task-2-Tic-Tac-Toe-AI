# Game Board
board = [" " for _ in range(9)]

# Display the Board
def print_board():
    print()
    print(board[0], "|", board[1], "|", board[2])
    print("--+---+--")
    print(board[3], "|", board[4], "|", board[5])
    print("--+---+--")
    print(board[6], "|", board[7], "|", board[8])
    print()

# Check Winner
def check_winner(player):
    winning_positions = [
        [0,1,2],
        [3,4,5],
        [6,7,8],
        [0,3,6],
        [1,4,7],
        [2,5,8],
        [0,4,8],
        [2,4,6]
    ]

    for position in winning_positions:
        if all(board[i] == player for i in position):
            return True

    return False

# Check Draw
def check_draw():
    return " " not in board
