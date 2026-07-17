import game
import random

while True:
    game.print_board()

    # Human Move
    position = int(input("Enter position (1-9): ")) - 1

    if game.board[position] == " ":
        game.board[position] = "X"
    else:
        print("Position already occupied!")
        continue

    if game.check_winner("X"):
        game.print_board()
        print("You Win!")
        break

    if game.check_draw():
        game.print_board()
        print("Match Draw!")
        break

    # Computer Move
    print("Computer is thinking...")

    empty_positions = []

    for i in range(9):
        if game.board[i] == " ":
            empty_positions.append(i)

    computer_move = random.choice(empty_positions)
    game.board[computer_move] = "O"

    if game.check_winner("O"):
        game.print_board()
        print("Computer Wins!")
        break

    if game.check_draw():
        game.print_board()
        print("Match Draw!")
        break
