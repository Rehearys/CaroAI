"""
ai/evaluator.py

Board evaluation logic for 4-in-a-row Caro AI.
"""

from typing import List

# =========================================================
# CONFIG IMPORTS
# =========================================================

from source_code.config import (
    AI_SYMBOL,
    PLAYER_SYMBOL,
    EMPTY_CELL,
    SCORE_WIN,
)

# =========================================================
# GAME IMPORTS
# =========================================================

from source_code.game.board import Board


class Evaluator:
    """
    Evaluate board state for Minimax / Alpha-Beta.
    """

    # =====================================================
    # HEURISTIC SCORES
    # =====================================================

    OPEN_TWO_SCORE = 100

    OPEN_THREE_SCORE = 1_000

    NEAR_WIN_SCORE = 5_000

    SINGLE_PIECE_SCORE = 10

    # Defensive multiplier
    DEFENSE_WEIGHT = 1.1

    # =====================================================
    # MAIN EVALUATION
    # =====================================================

    def evaluate_board(
        self,
        board: Board,
        ai_symbol: str = AI_SYMBOL,
    ) -> int:
        """
        Evaluate board from AI perspective.

        Positive score:
            favorable for AI

        Negative score:
            favorable for opponent
        """

        opponent = (
            PLAYER_SYMBOL
            if ai_symbol == AI_SYMBOL
            else AI_SYMBOL
        )

        ai_score = 0

        opponent_score = 0

        # =================================================
        # HORIZONTAL
        # =================================================

        for row in range(board.size):

            line = [
                board.get_cell(row, col)
                for col in range(board.size)
            ]

            ai_score += self.evaluate_line(
                line,
                ai_symbol,
            )

            opponent_score += self.evaluate_line(
                line,
                opponent,
            )

        # =================================================
        # VERTICAL
        # =================================================

        for col in range(board.size):

            line = [
                board.get_cell(row, col)
                for row in range(board.size)
            ]

            ai_score += self.evaluate_line(
                line,
                ai_symbol,
            )

            opponent_score += self.evaluate_line(
                line,
                opponent,
            )

        # =================================================
        # MAIN DIAGONALS
        # =================================================

        for start_row in range(board.size):

            line = []

            row = start_row
            col = 0

            while row < board.size and col < board.size:

                line.append(board.get_cell(row, col))

                row += 1
                col += 1

            ai_score += self.evaluate_line(
                line,
                ai_symbol,
            )

            opponent_score += self.evaluate_line(
                line,
                opponent,
            )

        for start_col in range(1, board.size):

            line = []

            row = 0
            col = start_col

            while row < board.size and col < board.size:

                line.append(board.get_cell(row, col))

                row += 1
                col += 1

            ai_score += self.evaluate_line(
                line,
                ai_symbol,
            )

            opponent_score += self.evaluate_line(
                line,
                opponent,
            )

        # =================================================
        # ANTI-DIAGONALS
        # =================================================

        for start_row in range(board.size):

            line = []

            row = start_row
            col = board.size - 1

            while row < board.size and col >= 0:

                line.append(board.get_cell(row, col))

                row += 1
                col -= 1

            ai_score += self.evaluate_line(
                line,
                ai_symbol,
            )

            opponent_score += self.evaluate_line(
                line,
                opponent,
            )

        for start_col in range(board.size - 1):

            line = []

            row = 0
            col = start_col

            while row < board.size and col >= 0:

                line.append(board.get_cell(row, col))

                row += 1
                col -= 1

            ai_score += self.evaluate_line(
                line,
                ai_symbol,
            )

            opponent_score += self.evaluate_line(
                line,
                opponent,
            )

        # =================================================
        # FINAL SCORE
        # =================================================

        final_score = (
            ai_score
            - int(opponent_score * self.DEFENSE_WEIGHT)
        )

        return final_score

    # =====================================================
    # LINE EVALUATION
    # =====================================================

    def evaluate_line(
        self,
        line: List[str],
        symbol: str,
    ) -> int:
        """
        Evaluate one line using sliding windows.
        """

        total_score = 0

        # Sliding window size = 4
        for start in range(len(line) - 3):

            window = line[start:start + 4]

            total_score += self.count_patterns(
                window,
                symbol,
            )

        return total_score

    # =====================================================
    # PATTERN SCORING
    # =====================================================

    def count_patterns(
        self,
        window: List[str],
        symbol: str,
    ) -> int:
        """
        Score a 4-cell window.
        """

        opponent = (
            PLAYER_SYMBOL
            if symbol == AI_SYMBOL
            else AI_SYMBOL
        )

        my_count = window.count(symbol)

        opp_count = window.count(opponent)

        empty_count = window.count(EMPTY_CELL)

        # -------------------------------------------------
        # BLOCKED WINDOW
        # -------------------------------------------------

        if my_count > 0 and opp_count > 0:
            return 0

        # -------------------------------------------------
        # WINNING WINDOW
        # -------------------------------------------------

        if my_count == 4:
            return SCORE_WIN

        # -------------------------------------------------
        # NEAR WIN
        # -------------------------------------------------

        if my_count == 3 and empty_count == 1:
            return self.NEAR_WIN_SCORE

        # -------------------------------------------------
        # OPEN TWO
        # -------------------------------------------------

        if my_count == 2 and empty_count == 2:
            return self.OPEN_TWO_SCORE

        # -------------------------------------------------
        # SINGLE DEVELOPMENT
        # -------------------------------------------------

        if my_count == 1 and empty_count == 3:
            return self.SINGLE_PIECE_SCORE

        return 0