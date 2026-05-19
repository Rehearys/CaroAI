"""
ai/move_generator.py

Generate candidate moves for Minimax / Alpha-Beta.
"""

from typing import List, Set, Tuple

# =========================================================
# CONFIG IMPORTS
# =========================================================

from source_code.config import (
    BOARD_SIZE,
    EMPTY_CELL,
)

# =========================================================
# GAME IMPORTS
# =========================================================

from source_code.game.board import Board


Move = Tuple[int, int]


class MoveGenerator:
    """
    Generate candidate moves near existing pieces.
    """

    def __init__(
        self,
        search_radius: int = 2,
    ) -> None:
        """
        Args:
            search_radius:
                Distance around existing pieces.
        """

        self.search_radius = search_radius

        self.center = BOARD_SIZE // 2

    # =====================================================
    # MAIN MOVE GENERATION
    # =====================================================

    def generate_candidate_moves(
        self,
        board: Board,
    ) -> List[Move]:
        """
        Generate candidate moves near existing pieces.

        Features:
        - Ignore occupied cells
        - Avoid duplicates
        - Prefer center positions
        """

        candidate_set: Set[Move] = set()

        # -------------------------------------------------
        # EMPTY BOARD
        # -------------------------------------------------

        if (
            len(board.get_empty_cells())
            == BOARD_SIZE * BOARD_SIZE
        ):

            return [(self.center, self.center)]

        # -------------------------------------------------
        # FIND EXISTING PIECES
        # -------------------------------------------------

        for row in range(board.size):

            for col in range(board.size):

                # Skip empty cells
                if board.get_cell(row, col) == EMPTY_CELL:
                    continue

                # -----------------------------------------
                # GENERATE NEARBY MOVES
                # -----------------------------------------

                for dr in range(
                    -self.search_radius,
                    self.search_radius + 1,
                ):

                    for dc in range(
                        -self.search_radius,
                        self.search_radius + 1,
                    ):

                        new_row = row + dr
                        new_col = col + dc

                        # Invalid move
                        if not board.is_valid_move(
                            new_row,
                            new_col,
                        ):
                            continue

                        candidate_set.add(
                            (new_row, new_col)
                        )

        candidates = list(candidate_set)

        # -------------------------------------------------
        # SORT BY CENTER PRIORITY
        # -------------------------------------------------

        candidates.sort(
            key=self._center_priority,
            reverse=True,
        )

        return candidates

    # =====================================================
    # DEBUG / FILTER HELPER
    # =====================================================

    def is_near_existing_piece(
        self,
        board: Board,
        row: int,
        col: int,
    ) -> bool:
        """
        Check whether move is near an existing piece.
        """

        for dr in range(
            -self.search_radius,
            self.search_radius + 1,
        ):

            for dc in range(
                -self.search_radius,
                self.search_radius + 1,
            ):

                new_row = row + dr
                new_col = col + dc

                # Out of bounds
                if (
                    new_row < 0
                    or new_row >= board.size
                    or new_col < 0
                    or new_col >= board.size
                ):
                    continue

                if (
                    board.get_cell(new_row, new_col)
                    != EMPTY_CELL
                ):
                    return True

        return False

    # =====================================================
    # CENTER PRIORITY
    # =====================================================

    def _center_priority(
        self,
        move: Move,
    ) -> int:
        """
        Prefer moves closer to board center.
        """

        row, col = move

        distance = (
            abs(row - self.center)
            + abs(col - self.center)
        )

        return -distance