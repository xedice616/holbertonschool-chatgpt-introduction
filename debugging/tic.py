#!/usr/bin/python3
def print_board(board):
    for row in board:
        print(" | ".join(row))
        print("-" * 5)

def check_winner(board):
    for row in board:
        if row.count(row[0]) == len(row) and row[0] != " ":
            return True

    for col in range(len(board[0])):
        if board[0][col] == board[1][col] == board[2][col] and board[0][col] != " ":
            return True

    if board[0][0] == board[1][1] == board[2][2] and board[0][0] != " ":
        return True

    if board[0][2] == board[1][1] == board[2][0] and board[0][2] != " ":
        return True

    return False

def is_full(board):
    for row in board:
        if " " in row:
            return False
    return True

def read_position(name, player):
    while True:
        try:
            value = int(input("Enter " + name + " (0, 1, or 2) for player " + player + ": "))
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue
        if value in (0, 1, 2):
            return value
        print("Invalid input. Please enter 0, 1, or 2.")

def tic_tac_toe():
    board = [[" "]*3 for _ in range(3)]
    player = "X"
    while True:
        print_board(board)
        row = read_position("row", player)
        col = read_position("column", player)
        if board[row][col] != " ":
            print("That spot is already taken! Try again.")
            continue

        board[row][col] = player
        if check_winner(board):
            print_board(board)
            print("Player " + player + " wins!")
            break
        if is_full(board):
            print_board(board)
            print("It's a draw!")
            break

        if player == "X":
            player = "O"
        else:
            player = "X"

if __name__ == "__main__":
    tic_tac_toe()
