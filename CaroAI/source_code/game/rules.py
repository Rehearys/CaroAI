# source_code/game/rules.py

"""
game/rules.py

Game rule checking for AI Caro.
"""

from typing import List, Tuple

from source_code.config import WIN_LENGTH
from source_code.game.board import Board


class Rules:
    """
    Handle game rules and terminal states.
    """

    # =====================================================
    # DIRECTIONS
    # =====================================================

    DIRECTIONS: List[Tuple[int, int]] = [
        (0, 1),    # Horizontal
        (1, 0),    # Vertical
        (1, 1),    # Main diagonal
        (1, -1),   # Anti diagonal
    ]

    # =====================================================
    # COUNT DIRECTION
    # =====================================================

    @staticmethod
    def count_direction(
        board: Board,
        row: int,
        col: int,
        symbol: str,
        dr: int,
        dc: int,
    ) -> int:
        """
        Count connected pieces in one direction.
        """

        count = 0

        current_row = row + dr
        current_col = col + dc

        while (
            0 <= current_row < board.size
            and 0 <= current_col < board.size
            and board.get_cell(
                current_row,
                current_col,
            ) == symbol
        ):

            count += 1

            current_row += dr
            current_col += dc

        return count

    # =====================================================
    # CHECK WINNER
    # =====================================================

    @classmethod
    def check_winner(
        cls,
        board: Board,
        row: int,
        col: int,
        symbol: str,
    ) -> bool:
        """
        Check whether move creates a win.
        """

        # Safety check
        if (
            board.get_cell(row, col)
            != symbol
        ):
            return False

        # Check 4 directions
        for dr, dc in cls.DIRECTIONS:

            total_count = 1

            # Forward
            total_count += cls.count_direction(
                board,
                row,
                col,
                symbol,
                dr,
                dc,
            )

            # Backward
            total_count += cls.count_direction(
                board,
                row,
                col,
                symbol,
                -dr,
                -dc,
            )

            # Win found
            if total_count >= WIN_LENGTH:
                return True

        return False

    # =====================================================
    # CHECK DRAW
    # =====================================================

    @staticmethod
    def check_draw(
        board: Board,
    ) -> bool:
        """
        Check draw state.
        """

        return board.is_full()


# =========================================================
# COMPATIBILITY FUNCTIONS
# =========================================================

def check_winner(
    board: Board,
    row: int,
    col: int,
    symbol: str,
) -> bool:
    """
    Wrapper function for compatibility.
    """

    return Rules.check_winner(
        board,
        row,
        col,
        symbol,
    )


def check_draw(
    board: Board,
) -> bool:
    """
    Wrapper function for compatibility.
    """

    return Rules.check_draw(board)