#!/usr/bin/python3


def print_board(board):
    for i, row in enumerate(board):
        if i:
            print("-" * 9)
        print(" | ".join(row))


def check_winner(board):
    # Check rows and columns
    for i in range(3):
        if board[i][0] == board[i][1] == board[i][2] != " ":
            return True

        if board[0][i] == board[1][i] == board[2][i] != " ":
            return True

    # Check diagonals
    if board[0][0] == board[1][1] == board[2][2] != " ":
        return True

    if board[0][2] == board[1][1] == board[2][0] != " ":
        return True

    return False


def read_coordinate(name, player):
    while True:
        value = input(
            f"Enter {name} (0, 1, or 2) for player {player}: "
        ).strip()

        if value in ("0", "1", "2"):
            return int(value)

        print("Invalid input. Enter 0, 1, or 2.")


def tic_tac_toe():
    board = [[" "] * 3 for _ in range(3)]
    player = "X"

    while True:
        print_board(board)

        try:
            row = read_coordinate("row", player)
            col = read_coordinate("column", player)

        except (EOFError, KeyboardInterrupt):
            print("\nGame ended.")
            return

        # Check if the spot is already taken
        if board[row][col] != " ":
            print("That spot is already taken! Try again.")
            continue

        # Place the player's mark
        board[row][col] = player

        # Check for a winner
        if check_winner(board):
            print_board(board)
            print(f"Player {player} wins!")
            return

        # Check for a draw
        if all(" " not in row for row in board):
            print_board(board)
            print("It's a draw!")
            return

        # Switch players
        player = "O" if player == "X" else "X"


if __name__ == "__main__":
    tic_tac_toe()