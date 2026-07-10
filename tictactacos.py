import random
from colorama import init, Fore, Style
init(autoreset=True)

def display_board(board):
    print()
    def colored(cell):
        if cell == 'X':
            return Fore.RED + cell + Style.RESET_ALL
        elif cell == 'O':
            return Fore.BLUE + cell + Style.RESET_ALL
        else:
            return Fore.YELLOW + cell + Style.RESET_ALL
    print(' ' + colored(board[0]) + ' | ' + colored(board[1]) + ' | ' + colored(board[2]))
    print(Fore.CYAN + '-----------' + Style.RESET_ALL)
    print(' ' + colored(board[3]) + ' | ' + colored(board[4]) + ' | ' + colored(board[5]))
    print(Fore.CYAN + '-----------' + Style.RESET_ALL)
    print(' ' + colored(board[6]) + ' | ' + colored(board[7]) + ' | ' + colored(board[8]))
    print()

def player_choice():
    symbol = ''
    while symbol not in ['X', 'O']:
        symbol = input(Fore.GREEN + "Do you want to be X or O? " + Style.RESET_ALL).upper()
    if symbol == 'X':
        return ('X', 'O')
    else:
        return ('O', 'X')
    
def player_move(board, symbol):
    move = -1
    while move not in range(1, 10) or not board[move - 1].isdigit(): 
        try:
            move=int(input(Fore.GREEN + "Choose your move (1-9): " + Style.RESET_ALL))
            if move not in range(1, 10) or not board [move - 1].isdigit():
                print(Fore.RED + "Invalid move. Please choose a number between 1 and 9 corresponding to an empty cell." + Style.RESET_ALL)
        
  
        except ValueError:
         

         print(Fore.RED + "Invalid input. Please enter a number between 1 and 9." + Style.RESET_ALL)
    board[move - 1] = symbol

def ai_move(board, ai_symbol, player_symbol):
    # Check if AI can win in the next move
   
    for i in range(9):
        if board[i].isdigit():
            board_copy = board.copy()
            board_copy[i] = ai_symbol
            if check_win(board_copy, ai_symbol):
                board[i] = ai_symbol
                return

    # Check if player can win in the next move and block it
    for i in range(9):
        if board[i].isdigit():
            board_copy = board.copy()
            board_copy[i] = player_symbol
            if check_win(board_copy, player_symbol):
                board[i] = ai_symbol
                return
    possible_moves= [i for i in range(9) if board[i].isdigit()]
    if possible_moves:
        move = random.choice(possible_moves)
        board[move] = ai_symbol

def check_win(board, symbol):
    win_conditions = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],  # Horizontal
        [0, 3, 6], [1, 4, 7], [2, 5, 8],  # Vertical
        [0, 4, 8], [2, 4, 6]              # Diagonal
    ]
    for  c in win_conditions:

        if board[c[0]] == board[c[1]] == board[c[2]] == symbol:
            return True
        else:
            return False


def check_full(board):
    return all(not cell.isdigit() for cell in board)
 

def tic_tac_toe():
    print(Fore.GREEN + "welcome to tic-tac-toe!"+ Style.RESET_ALL)
    name=input(Fore.GREEN + "Please enter your name: " + Style.RESET_ALL)
    while True:
        board = ['1', '2', '3', '4', '5', '6', '7', '8', '9']
        player_symbol, ai_symbol = player_choice()
        turn = 'Player'
        game_on = True
        while game_on:
            display_board(board)
            if turn == 'Player':
                player_move(board, player_symbol)
                if check_win(board,player_symbol):
                    display_board(board)
                    print(Fore.GREEN + f"Congratulations {name}, you have won the game!" + Style.RESET_ALL)
                    game_on = False
                else:
                    if check_full(board):
                        display_board(board)
                        print(Fore.YELLOW + "you WON!!" + Style.RESET_ALL)
                        break
                    else:
                        turn = 'AI'
            else:
                ai_move(board, ai_symbol, player_symbol)
                if check_win(board, ai_symbol):
                    display_board(board)
                    print(Fore.RED + "The AI has won the game!" + Style.RESET_ALL)
                    game_on = False
                else:
                    if check_full(board):
                        display_board(board)
                        print(Fore.YELLOW + "The game is a draw!" + Style.RESET_ALL)
                        break
                    else:
                        turn = 'Player'
        play_again = input(Fore.GREEN + "Do you want to play again? (Y/N): " + Style.RESET_ALL).upper()
        if play_again != 'Y':
            print(Fore.GREEN + "Thank you for playing Tic-Tac-Toe!" + Style.RESET_ALL)
            break
if __name__ == "__main__":
            
            tic_tac_toe()
           