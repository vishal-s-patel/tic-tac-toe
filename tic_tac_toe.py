def display_board(board):
    print(board[1] + '|' + board[2] + "|" +board[3])
    print(board[4] + '|' + board[5] + "|" + board[6])
    print(board[7] + '|' + board[8] + "|" + board[9])

def player_input():
    player1 = ''
    while player1 != 'X' and player1 != 'O':
        player1 = input("Player 1, Please pick a marker 'X' or 'O'").upper()
    if player1 == 'X':
        player2 = 'O'
    else:
        player2 = 'X'
    return player1, player2

def space_check(board, position):
    return board[position] == ' '

def full_board_check(board):
    for i in range(1, 10):
        if space_check(board, i):
            return False
    return True

def player_choice(board):
    position = 0
    while position not in [1,2,3,4,5,6,7,8,9] or not space_check(board, position):
        position = int(input("Choose your next position: (1-9)"))

    return position

def place_marker(board, marker, position):
    board[position] = marker

def win_check(board, mark):
    winner = ''
    winning_combination = [
        [1,2,3],
        [1,4,7],
        [1,5,9],
        [2,5,8],
        [3,5,7],
        [3,6,9],
        [4,5,6],
        [7,8,9]]
    for a,b,c in winning_combination:
        if board[a] == mark and board[b] == mark and board[c] == mark:
            winner = mark
            break
    return winner

def replay():
    return input('Do you want to play again? Enter Yes or No: ').lower().startswith('y')

print('Welcome to Tic Tac Toe!')

while True:
    the_board = [' '] * 10
    p1, p2 = player_input()
    play_game = input('Are you ready to play? Enter Yes or No.')

    if play_game.lower()[0] == 'y':
        game_on = True
    else:
        game_on = False

    player1_turn = True

    while game_on:
        if player1_turn:
            display_board(the_board)
            pick = player_choice(the_board)
            place_marker(the_board, p1, pick)

            if win_check(the_board, p1):
                display_board(the_board)
                print('Congratulations! You have won the game!')
                game_on = False
            else:
                if full_board_check(the_board):
                    display_board(the_board)
                    print('The game is draw!')
                    break
                else:
                    player1_turn = False
        else:
            display_board(the_board)
            pick = player_choice(the_board)
            place_marker(the_board, p2, pick)

            if win_check(the_board, p2):
                display_board(the_board)
                print('Player 2 has won!')
                game_on = False
            else:
                if full_board_check(the_board):
                    display_board(the_board)
                    print('The game is draw!')
                    break
                else:
                    player1_turn = True

    if not replay():
        break