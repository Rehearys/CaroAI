"""
ai/minimax.py

Depth-limited Minimax implementation
for 4-in-a-row Caro AI.
"""

from dataclasses import dataclass
from math import inf
from typing import Optional, Tuple

# =========================================================
# CONFIG IMPORTS
# =========================================================

from source_code.config import (
    AI_SYMBOL,
    PLAYER_SYMBOL,
    MAX_DEPTH,
    SCORE_WIN,
    SCORE_LOSE,
    SCORE_DRAW,
)

# =========================================================
# GAME IMPORTS
# =========================================================

from source_code.game.board import Board
from source_code.game.rules import (
    check_draw,
    check_winner,
)

# =========================================================
# AI IMPORTS
# =========================================================

from source_code.ai.evaluator import Evaluator
from source_code.ai.move_generator import MoveGenerator


Move = Tuple[int, int]


@dataclass
class SearchResult:
    """
    Result returned by minimax search.
    """

    best_move: Optional[Move]

    evaluation_score: int

    explored_nodes: int


class MinimaxAI:
    """
    Depth-limited Minimax AI.
    """

    def __init__(
        self,
        depth: int = MAX_DEPTH,
    ) -> None:

        self.depth = depth

        self.evaluator = Evaluator()

        self.move_generator = MoveGenerator()

        self.nodes_explored = 0

    # =====================================================
    # PUBLIC API
    # =====================================================

    def get_best_move(
        self,
        board: Board,
    ) -> SearchResult:
        """
        Find best move using Minimax.
        """

        self.nodes_explored = 0

        candidate_moves = (
            self.move_generator.generate_candidate_moves(
                board
            )
        )

        # -------------------------------------------------
        # NO MOVES
        # -------------------------------------------------

        if not candidate_moves:

            return SearchResult(
                best_move=None,
                evaluation_score=0,
                explored_nodes=0,
            )

        best_move: Optional[Move] = None

        best_score = -inf

        # =================================================
        # ROOT SEARCH
        # =================================================

        for move in candidate_moves:

            row, col = move

            board.make_move(
                row,
                col,
                AI_SYMBOL,
            )

            score = self._minimax(
                board=board,
                depth=self.depth - 1,
                is_maximizing=False,
                last_move=move,
                last_player=AI_SYMBOL,
            )

            board.undo_move(row, col)

            if score > best_score:

                best_score = score

                best_move = move

        return SearchResult(
            best_move=best_move,
            evaluation_score=int(best_score),
            explored_nodes=self.nodes_explored,
        )

    # =====================================================
    # RECURSIVE MINIMAX
    # =====================================================

    def _minimax(
        self,
        board: Board,
        depth: int,
        is_maximizing: bool,
        last_move: Move,
        last_player: str,
    ) -> int:
        """
        Recursive minimax search.
        """

        self.nodes_explored += 1

        last_row, last_col = last_move

        # =================================================
        # TERMINAL STATES
        # =================================================

        if check_winner(
            board,
            last_row,
            last_col,
            AI_SYMBOL,
        ):
            return SCORE_WIN

        if check_winner(
            board,
            last_row,
            last_col,
            PLAYER_SYMBOL,
        ):
            return SCORE_LOSE

        if check_draw(board):
            return SCORE_DRAW

        # =================================================
        # DEPTH LIMIT
        # =================================================

        if depth == 0:

            return self.evaluator.evaluate_board(
                board,
                AI_SYMBOL,
            )

        # =================================================
        # GENERATE MOVES
        # =================================================

        candidate_moves = (
            self.move_generator.generate_candidate_moves(
                board
            )
        )

        # =================================================
        # MAXIMIZING PLAYER (AI)
        # =================================================

        if is_maximizing:

            best_score = -inf

            for move in candidate_moves:

                row, col = move

                board.make_move(
                    row,
                    col,
                    AI_SYMBOL,
                )

                score = self._minimax(
                    board=board,
                    depth=depth - 1,
                    is_maximizing=False,
                    last_move=move,
                    last_player=AI_SYMBOL,
                )

                board.undo_move(row, col)

                best_score = max(
                    best_score,
                    score,
                )

            return int(best_score)

        # =================================================
        # MINIMIZING PLAYER (HUMAN)
        # =================================================

        best_score = inf

        for move in candidate_moves:

            row, col = move

            board.make_move(
                row,
                col,
                PLAYER_SYMBOL,
            )

            score = self._minimax(
                board=board,
                depth=depth - 1,
                is_maximizing=True,
                last_move=move,
                last_player=PLAYER_SYMBOL,
            )

            board.undo_move(row, col)

            best_score = min(
                best_score,
                score,
            )

        return int(best_score)