import math

game_board = []
for i in range(9):
    game_board.append(" ")

player = "X"
computer = "O"

def show_board():
    print()
    print(game_board[0], "|", game_board[1], "|", game_board[2])
    print("--+---+--")
    print(game_board[3], "|", game_board[4], "|", game_board[5])
    print("--+---+--")
    print(game_board[6], "|", game_board[7], "|", game_board[8])
    print()

def check_win(symbol):
    if game_board[0] == symbol and game_board[1] == symbol and game_board[2] == symbol:
        return True
    if game_board[3] == symbol and game_board[4] == symbol and game_board[5] == symbol:
        return True
    if game_board[6] == symbol and game_board[7] == symbol and game_board[8] == symbol:
        return True
    if game_board[0] == symbol and game_board[3] == symbol and game_board[6] == symbol:
        return True
    if game_board[1] == symbol and game_board[4] == symbol and game_board[7] == symbol:
        return True
    if game_board[2] == symbol and game_board[5] == symbol and game_board[8] == symbol:
        return True
    if game_board[0] == symbol and game_board[4] == symbol and game_board[8] == symbol:
        return True
    if game_board[2] == symbol and game_board[4] == symbol and game_board[6] == symbol:
        return True
    return False

def check_draw():
    for space in game_board:
        if space == " ":
            return False
    return True

def minimax_turn(is_ai_turn):
    if check_win(computer):
        return 1
    if check_win(player):
        return -1
    if check_draw():
        return 0

    if is_ai_turn:
        best = -100
        for i in range(9):
            if game_board[i] == " ":
                game_board[i] = computer
                score = minimax_turn(False)
                game_board[i] = " "
                if score > best:
                    best = score
        return best
    else:
        best = 100
        for i in range(9):
            if game_board[i] == " ":
                game_board[i] = player
                score = minimax_turn(True)
                game_board[i] = " "
                if score < best:
                    best = score
        return best

def computer_move():
    best_score = -100
    best_pos = 0

    for i in range(9):
        if game_board[i] == " ":
            game_board[i] = computer
            score = minimax_turn(False)
            game_board[i] = " "

            if score > best_score:
                best_score = score
                best_pos = i

    game_board[best_pos] = computer

def player_move():
    while True:
        pos = input("Enter position (1-9): ")
        if pos.isdigit():
            pos = int(pos) - 1
            if pos >= 0 and pos <= 8:
                if game_board[pos] == " ":
                    game_board[pos] = player
                    break
        print("Invalid move, try again.")

print("TIC TAC TOE")
print("You = X | Computer = O")

show_board()

while True:
    player_move()
    show_board()

    if check_win(player):
        print("You win!")
        break
    if check_draw():
        print("Match Draw!")
        break

    computer_move()
    print("Computer move:")
    show_board()

    if check_win(computer):
        print("Computer wins!")
        break
    if check_draw():
        print("Match Draw!")
        break

