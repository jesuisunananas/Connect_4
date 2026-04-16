from board import Board
from player import Player
import os
import random
import argparse
import json

def load_board_from_json(json_path: str) -> list[list[str]]:
    with open(json_path, 'r') as f:
        data = json.load(f)
        return data["board"]

def run_game_loop(rows: int=6, cols: int=7, solve_board_json_path: str=None) -> None:
    if solve_board_json_path:
        game_board = Board(game_board=load_board_from_json(solve_board_json_path))
        player_1 = game_board.check_win_for_given_board("x")
        player_2 = game_board.check_win_for_given_board("o")
        if player_1:
            print(f"Player 1 with token x has won!")
        elif player_2:
            print(f"Player 2 with token o has won!")
        else:
            print("Draw")
    
    else:  
        game_board = Board(rows, cols)
        users = [Player("player_1", "x"), Player("player_2", "o")]
        active_user = random.randint(0, 1)

        print("Starting Connect 4...")
        os.system('clear')

        while True:
            game_board.print_board()
            current_user = users[active_user]
            column_input = input(f"Please input a column number between 1 and {game_board.get_cols()} to drop your token, {current_user.name}: ")
            
            try:
                column = int(column_input)
            except ValueError:
                print("Invalid input. Please enter a whole number.")
                input("Press enter to continue...")
                continue

            try:
                game_board.drop_piece(column, current_user.token)
            except ValueError as e:
                print(e)
                continue

            status = game_board.check_win_from_last_move()

            if status == "draw":
                print("Draw!")
                break
            elif status:
                print(f"{current_user.name} has won!")
                break
                
            active_user = int(not active_user)
            os.system('clear')

        os.system('clear')
        game_board.print_board()
        print("Thanks for playing!")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument('--rows', type=int, default=6, help='Number of rows')
    parser.add_argument('--cols', type=int, default=7, help='Number of columns')
    parser.add_argument('--solve_board_json_path', type=str, default=None, help='Determine if board at path has a win')
    args = parser.parse_args()
    run_game_loop(rows = args.rows, cols = args.cols, solve_board_json_path = args.solve_board_json_path)