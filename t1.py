def display_board(board):
    """
    Display the game board.
    
    Args:
        board: A 2D list representing the game board
    """
    for row in board:
        print(" | ".join(row))
        print("-" * (len(row) * 4 - 1))

def assign_keys(choice):
    """
    Assign symbols to players based on Player 1's choice.
    
    Args:
        choice (str): Player 1's choice, either 'X' or 'O'.
    
    Returns:
        tuple: (player1_symbol, player2_symbol)
    
    Raises:
        ValueError: If choice is not 'X' or 'O'.
    """
    choice = choice.upper()
    if choice == 'X':
        return ('X', 'O')
    elif choice == 'O':
        return ('O', 'X')
    else:
        raise ValueError("Invalid choice. Please choose 'X' or 'O'.")
    
def assign_keys():
    """
    Assign symbols to players based on Player 1's choice.
    
    Returns:
        tuple: (player1_symbol, player2_symbol)
    """
    while True:
        choice = input("Player 1, choose 'X' or 'O': ").upper()
        if choice in ['X', 'O']:
            return ('X', 'O') if choice == 'X' else ('O', 'X')
        else:
            print("Invalid choice. Please choose 'X' or 'O'.")
            
def check_winning_conditions(board, player_symbol):
    """
    Check if the player with the given symbol has won the game.
    
    Args:
        board (list): A flat list of 9 elements representing the game board (positions 0-8).
        player_symbol (str): The symbol of the player ('X' or 'O').
    
    Returns:
        bool: True if the player has a winning condition, False otherwise.
    """
    # Define all 8 winning conditions (rows, columns, diagonals)
    win_conditions = [
        [0, 1, 2],  # top row
        [3, 4, 5],  # middle row
        [6, 7, 8],  # bottom row
        [0, 3, 6],  # left column
        [1, 4, 7],  # middle column
        [2, 5, 8],  # right column
        [0, 4, 8],  # diagonal top-left to bottom-right
        [2, 4, 6]   # diagonal top-right to bottom-left
    ]
    
    # Check each winning condition
    for condition in win_conditions:
        if all(board[i] == player_symbol for i in condition):
            return True
    return False    
def check_game_status(board):
        """
        Check the current status of the game.
        
        Args:
            board (list): A flat list of 9 elements representing the game board (positions 0-8).
        
        Returns:
            str: 'X wins' if X has won, 'O wins' if O has won, 'draw' if the board is full with no winner, 'ongoing' otherwise.
        """
        # Define all 8 winning conditions (rows, columns, diagonals)
        win_conditions = [
            [0, 1, 2],  # top row
            [3, 4, 5],  # middle row
            [6, 7, 8],  # bottom row
            [0, 3, 6],  # left column
            [1, 4, 7],  # middle column
            [2, 5, 8],  # right column
            [0, 4, 8],  # diagonal top-left to bottom-right
            [2, 4, 6]   # diagonal top-right to bottom-left
        ]
        
        # Check for X win
        for condition in win_conditions:
            if all(board[i] == 'X' for i in condition):
                return 'X wins'
        
        # Check for O win
        for condition in win_conditions:
            if all(board[i] == 'O' for i in condition):
                return 'O wins'
        
        # Check for draw (board full)
        if all(cell != ' ' for cell in board):  # Assuming empty cells are ' '
            return 'draw'
        
        # Game ongoing
        return 'ongoing'
    
def main():
        """
    Main function to run the Tic-Tac-Toe game.
        """
        # Initialize the board as a flat list of 9 empty spaces
        board = [' '] * 9
        
        # Assign symbols to players
        player1_symbol, player2_symbol = assign_keys()
        
        # Start with player 1
        current_player = player1_symbol
        
        while True:
            # Convert board to 2D for display
            board_2d = [board[i:i+3] for i in range(0, 9, 3)]
            display_board(board_2d)
            
            # Get player's move
            try:
                move = int(input(f"Player {current_player}, enter position (0-8): "))
                if move < 0 or move > 8 or board[move] != ' ':
                    print("Invalid move. Try again.")
                    continue
            except ValueError:
                print("Invalid input. Enter a number between 0 and 8.")
                continue
            
            # Update board
            board[move] = current_player
            
            # Check game status
            status = check_game_status(board)
            if status != 'ongoing':
                # Display final board
                board_2d = [board[i:i+3] for i in range(0, 9, 3)]
                display_board(board_2d)
                print(status)
                break
            
            # Switch to the other player
            current_player = player2_symbol if current_player == player1_symbol else player1_symbol

# To run the game, call main() at the end of the file or in an if __name__ == "__main__" block
if __name__ == "__main__":
    main()