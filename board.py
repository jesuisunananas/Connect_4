class Board:
    def __init__(self, board_rows: int=6, board_cols: int=7, game_board: list[list[str]] = None):
        if game_board:
            self._game_board = game_board
            self._cols = len(game_board[0])
            self._rows = len(game_board)
        else:
            self._cols = board_cols
            self._rows = board_rows
            self._game_board = [["*" for _ in range(self._cols)] for _ in range(self._rows)]
        self._board_heights = {}
        self._last_piece_placed = []

    def get_cols(self) -> int:
        return self._cols
    
    def get_rows(self) -> int:
        return self._rows
    
    def drop_piece(self, col: int, piece: str) -> None:
        self._check_col_width(col)
        height = self._board_heights.get(str(col-1), self.get_rows() - 1)
        self._check_col_full(height)
        self._game_board[height][col-1] = piece
        self._board_heights[str(col-1)] = height - 1
        self._last_piece_placed = [height, col-1]
        return

    def _check_col_width(self, col: int) -> bool:
        if col < 1 or col > self._cols:
            raise ValueError("Column must be between 1 and length of columns")
        return True

    def _check_col_full(self, height: int) -> bool:
        if height < 0:
            raise ValueError("Column is full, no more pieces can be placed")
        return True
    
    def check_win_from_last_move(self) -> str:
        """
        Used when checking if a win has occured after a piece has been dropped
        """
        start_row, start_col = self._last_piece_placed
        token = self._game_board[start_row][start_col]

        axes = [
            [(0, 1), (0, -1)],
            [(1, 0)],
            [(1, 1), (-1, -1)],
            [(1, -1), (-1, 1)]
        ]

        for axis in axes:
            count = 1

            for x, y in axis:
                row, col = start_row + x, start_col + y

                while 0 <= row < self.get_rows() and 0 <= col < self.get_cols() and self._game_board[row][col] == token:
                    count += 1
                    row += x
                    col += y
                    
            if count >= 4:
                return token

        if self._is_board_full():
            return "draw"

        return None
    
    def _is_board_full(self) -> bool:
        for char in self._game_board[0]:
            if char == "*":
                return False
        return True

    def check_win_for_given_board(self, token: str) -> bool:
        """
        Used when checking if a given board has a win
        """
        for i in range(self.get_rows()):
            for j in range(self.get_cols() - 3):
                if self._game_board[i][j] == token and self._game_board[i][j+1] == token and self._game_board[i][j+2] == token and self._game_board[i][j+3] == token:
                    return True
        
        for i in range(self.get_rows() - 3):
            for j in range(self.get_cols()):
                if self._game_board[i][j] == token and self._game_board[i+1][j] == token and self._game_board[i+2][j] == token and self._game_board[i+3][j] == token:
                    return True

        for i in range(self.get_rows() - 3):
            for j in range(self.get_cols() - 3):
                if self._game_board[i][j] == token and self._game_board[i+1][j+1] == token and self._game_board[i+2][j+2] == token and self._game_board[i+3][j+3] == token:
                    return True

        for i in range(self.get_rows() - 3):
            for j in range(3, self.get_cols()):
                if self._game_board[i][j] == token and self._game_board[i+1][j-1] == token and self._game_board[i+2][j-2] == token and self._game_board[i+3][j-3] == token:
                    return True
        return False
    
    def print_board(self) -> None:
        for row in range(self._rows):
            for char in self._game_board[row]:
                print(char, end=" ")
            print()