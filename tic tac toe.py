board = [" ", " ", " ",
         " ", " ", " ",
         " ", " ", " "]
def print_board():
    print()
    print(board[0], "|", board[1], "|", board[2])
    print("---------")
    print(board[3], "|", board[4], "|", board[5])
    print("---------")
    print(board[6], "|", board[7], "|", board[8])
    print()
def check_winner(player):
    if board[0] == player and board[1] == player and board[2] == player:
        return True
    if board[3] == player and board[4] == player and board[5] == player:
        return True
    if board[6] == player and board[7] == player and board[8] == player:
        return True
    if board[0] == player and board[3] == player and board[6] == player:
        return True
    if board[1] == player and board[4] == player and board[7] == player:
        return True
    if board[2] == player and board[5] == player and board[8] == player:
        return True
    if board[0] == player and board[4] == player and board[8] == player:
        return True
    if board[2] == player and board[4] == player and board[6] == player:
        return True
    return False
def board_full():
    for i in board:
        if i == " ":
            return False
    return True
def minimax(ai_turn):
    if check_winner("O"):
        return 1
    if check_winner("X"):
        return -1
    if board_full():
        return 0
    if ai_turn:
        best = -100
        for i in range(9):
            if board[i] == " ":
                board[i] = "O"
                score = minimax(False)
                board[i] = " "
                if score > best:
                    best = score
        return best
    else:
        best = 100
        for i in range(9):
            if board[i] == " ":
                board[i] = "X"
                score = minimax(True)
                board[i] = " "
                if score < best:
                    best = score
        return best
def computer_move():
    best_score = -100
    best_move = 0
    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            score = minimax(False)
            board[i] = " "
            if score > best_score:
                best_score = score
                best_move = i
    board[best_move] = "O"
print("Tic Tac Toe")
print("Player = X")
print("Computer = O")
print()
print("Positions")
print("1 2 3")
print("4 5 6")
print("7 8 9")
while True:
    print_board()
    move = int(input("Enter your position (1-9): "))
    if move < 1 or move > 9:
        print("Invalid Position")
        continue
    if board[move - 1] != " ":
        print("Position Already Filled")
        continue
    board[move - 1] = "X"
    if check_winner("X"):
        print_board()
        print("You Win!")
        break
    if board_full():
        print_board()
        print("Match Draw")
        break
    computer_move()
    if check_winner("O"):
        print_board()
        print("Computer Wins!")
        break
    if board_full():
        print_board()
        print("Match Draw")
        break
