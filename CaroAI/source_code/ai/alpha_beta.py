# source_code/ai/alpha_beta.py

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Optional

# =========================================================
# AI IMPORTS
# =========================================================

from source_code.ai.evaluator import Evaluator
from source_code.ai.move_generator import MoveGenerator

# =========================================================
# CONFIG IMPORTS
# =========================================================

from source_code.config import (
    AI_SYMBOL,
    MAX_DEPTH,
    PLAYER_SYMBOL,
    SCORE_DRAW,
    SCORE_LOSE,
    SCORE_WIN,
)

# =========================================================
# GAME IMPORTS
# =========================================================

from source_code.game.board import Board
from source_code.game.rules import check_draw, check_winner


@dataclass
class AlphaBetaResult:
    """
    Result returned by AlphaBetaAI.
    """

    best_move: Optional[tuple[int, int]]
    evaluation_score: int
    explored_nodes: int


class AlphaBetaAI:
    """
    Alpha-Beta pruning AI for 4-in-a-row Caro.
    """

    def __init__(
        self,
        depth: int = MAX_DEPTH,
    ) -> None:

        self.depth = depth

        self.evaluator = Evaluator()

        self.move_generator = MoveGenerator()

        self.nodes_explored: int = 0

    # =====================================================
    # PUBLIC API
    # =====================================================

    def get_best_move(self, board: Board) -> AlphaBetaResult:
        """
        Find best move using alpha-beta pruning.
        """

        self.nodes_explored = 0

        candidate_moves = (
            self.move_generator.generate_candidate_moves(board)
        )

        # -------------------------------------------------
        # Fallback to center
        # -------------------------------------------------

        if not candidate_moves:

            center = board.size // 2

            return AlphaBetaResult(
                best_move=(center, center),
                evaluation_score=0,
                explored_nodes=0,
            )

        best_move: Optional[tuple[int, int]] = None

        best_score = -math.inf

        alpha = -math.inf
        beta = math.inf

        # =================================================
        # ROOT SEARCH
        # =================================================

        for row, col in candidate_moves:

            board.make_move(row, col, AI_SYMBOL)

            score = self._alpha_beta(
                board=board,
                depth=self.depth - 1,
                alpha=alpha,
                beta=beta,
                is_maximizing=False,
                last_move=(row, col),
                last_player=AI_SYMBOL,
            )

            board.undo_move(row, col)

            if score > best_score:

                best_score = score

                best_move = (row, col)

            alpha = max(alpha, best_score)

        return AlphaBetaResult(
            best_move=best_move,
            evaluation_score=int(best_score),
            explored_nodes=self.nodes_explored,
        )

    # =====================================================
    # RECURSIVE ALPHA-BETA
    # =====================================================

    def _alpha_beta(
        self,
        board: Board,
        depth: int,
        alpha: float,
        beta: float,
        is_maximizing: bool,
        last_move: tuple[int, int],
        last_player: str,
    ) -> int:
        """
        Recursive alpha-beta search.
        """

        self.nodes_explored += 1

        # -------------------------------------------------
        # TERMINAL CHECKS
        # -------------------------------------------------

        last_row, last_col = last_move

        if check_winner(
            board,
            last_row,
            last_col,
            last_player,
        ):

            if last_player == AI_SYMBOL:
                return SCORE_WIN

            return SCORE_LOSE

        if check_draw(board):
            return SCORE_DRAW

        # -------------------------------------------------
        # DEPTH LIMIT
        # -------------------------------------------------

        if depth == 0:
            return self.evaluator.evaluate_board(board)

        # -------------------------------------------------
        # GENERATE MOVES
        # -------------------------------------------------

        candidate_moves = (
            self.move_generator.generate_candidate_moves(board)
        )

        # =================================================
        # MAXIMIZING PLAYER (AI)
        # =================================================

        if is_maximizing:

            max_eval = -math.inf

            for row, col in candidate_moves:

                board.make_move(row, col, AI_SYMBOL)

                evaluation = self._alpha_beta(
                    board=board,
                    depth=depth - 1,
                    alpha=alpha,
                    beta=beta,
                    is_maximizing=False,
                    last_move=(row, col),
                    last_player=AI_SYMBOL,
                )

                board.undo_move(row, col)

                max_eval = max(max_eval, evaluation)

                alpha = max(alpha, evaluation)

                # -----------------------------------------
                # BETA CUTOFF
                # -----------------------------------------

                if alpha >= beta:
                    break

            return int(max_eval)

        # =================================================
        # MINIMIZING PLAYER (HUMAN)
        # =================================================

        min_eval = math.inf

        for row, col in candidate_moves:

            board.make_move(row, col, PLAYER_SYMBOL)

            evaluation = self._alpha_beta(
                board=board,
                depth=depth - 1,
                alpha=alpha,
                beta=beta,
                is_maximizing=True,
                last_move=(row, col),
                last_player=PLAYER_SYMBOL,
            )

            board.undo_move(row, col)

            min_eval = min(min_eval, evaluation)

            beta = min(beta, evaluation)

            # ---------------------------------------------
            # ALPHA CUTOFF
            # ---------------------------------------------

            if alpha >= beta:
                break

        return int(min_eval)