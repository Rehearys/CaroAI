# source_code/game/board.py

"""
game/board.py

Board management for AI Caro.
"""

from typing import List, Tuple

from source_code.config import BOARD_SIZE


class Board:
    """
    Represents the game board.
    """

    EMPTY_CELL: str = "."

    # =====================================================
    # INIT
    # =====================================================

    def __init__(self) -> None:

        self.size: int = BOARD_SIZE

        self.grid: List[List[str]] = []

        # Alias for compatibility
        self.board = self.grid

        self.move_count: int = 0

        self.reset_board()

    # =====================================================
    # RESET
    # =====================================================

    def reset_board(self) -> None:
        """
        Reset board to empty state.
        """

        self.grid = [
            [
                self.EMPTY_CELL
                for _ in range(self.size)
            ]
            for _ in range(self.size)
        ]

        # Keep alias updated
        self.board = self.grid

        self.move_count = 0

    # =====================================================
    # DISPLAY
    # =====================================================

    def print_board(self) -> None:
        """
        Print board in console.
        """

        print("\n    ", end="")

        for col in range(self.size):
            print(f"{col} ", end="")

        print("\n")

        for row in range(self.size):

            print(f"{row:2}  ", end="")

            for col in range(self.size):

                print(
                    f"{self.grid[row][col]} ",
                    end="",
                )

            print()

        print()

    # =====================================================
    # MOVE VALIDATION
    # =====================================================

    def is_valid_move(
        self,
        row: int,
        col: int,
    ) -> bool:
        """
        Check if move is valid.
        """

        # Out of bounds
        if row < 0 or row >= self.size:
            return False

        if col < 0 or col >= self.size:
            return False

        # Occupied cell
        return (
            self.grid[row][col]
            == self.EMPTY_CELL
        )

    # =====================================================
    # MAKE MOVE
    # =====================================================

    def make_move(
        self,
        row: int,
        col: int,
        symbol: str,
    ) -> bool:
        """
        Place symbol on board.
        """

        if not self.is_valid_move(row, col):
            return False

        self.grid[row][col] = symbol

        self.move_count += 1

        return True

    # =====================================================
    # UNDO MOVE
    # =====================================================

    def undo_move(
        self,
        row: int,
        col: int,
    ) -> None:
        """
        Undo move.
        """

        if (
            self.grid[row][col]
            != self.EMPTY_CELL
        ):

            self.grid[row][col] = (
                self.EMPTY_CELL
            )

            self.move_count -= 1

    # =====================================================
    # BOARD STATE
    # =====================================================

    def is_full(self) -> bool:
        """
        Check if board is full.
        """

        return (
            self.move_count
            >= self.size * self.size
        )

    # =====================================================
    # GET EMPTY CELLS
    # =====================================================

    def get_empty_cells(
        self,
    ) -> List[Tuple[int, int]]:
        """
        Return all empty cells.
        """

        empty_cells: List[
            Tuple[int, int]
        ] = []

        for row in range(self.size):

            for col in range(self.size):

                if (
                    self.grid[row][col]
                    == self.EMPTY_CELL
                ):

                    empty_cells.append(
                        (row, col)
                    )

        return empty_cells

    # =====================================================
    # GET CELL
    # =====================================================

    def get_cell(
        self,
        row: int,
        col: int,
    ) -> str:
        """
        Get board cell value.
        """

        return self.grid[row][col]

    # =====================================================
    # COPY BOARD
    # =====================================================

    def copy(self) -> "Board":
        """
        Create deep copy of board.
        """

        new_board = Board()

        new_board.grid = [
            row.copy()
            for row in self.grid
        ]

        new_board.board = new_board.grid

        new_board.move_count = self.move_count

        return new_board