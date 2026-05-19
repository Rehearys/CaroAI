"""
main.py

Console entry point for AI Caro (4-in-a-row).
"""

from __future__ import annotations

import time
from typing import Tuple

# =========================================================
# CONFIG IMPORT
# =========================================================

from source_code.config import (
    AI_SYMBOL,
    BOARD_SIZE,
    MAX_DEPTH,
    PLAYER_SYMBOL,
)

# =========================================================
# GAME IMPORTS
# =========================================================

from source_code.game.board import Board
from source_code.game.rules import Rules

# =========================================================
# UI IMPORTS
# =========================================================

from source_code.ui.console_ui import ConsoleUI

# =========================================================
# AI IMPORTS
# =========================================================

from source_code.ai.minimax import MinimaxAI
from source_code.ai.alpha_beta import AlphaBetaAI


def choose_algorithm() -> str:
    """
    Ask user to choose AI algorithm.
    """

    print("\n=== AI ALGORITHM SELECTION ===")
    print("1. Minimax")
    print("2. Alpha-Beta Pruning")

    while True:

        choice = input("Choose algorithm (1 or 2): ").strip()

        if choice == "1":
            return "minimax"

        if choice == "2":
            return "alphabeta"

        print("Invalid choice. Please enter 1 or 2.")


def create_ai(algorithm_name: str):
    """
    Create AI instance.
    """

    if algorithm_name == "minimax":
        return MinimaxAI(depth=MAX_DEPTH)

    return AlphaBetaAI(depth=MAX_DEPTH)


def print_game_header(algorithm_name: str) -> None:
    """
    Print game header.
    """

    print("\n" + "=" * 50)
    print("AI CARO — 4 IN A ROW")
    print("=" * 50)

    print(f"Board Size     : {BOARD_SIZE}x{BOARD_SIZE}")
    print("Win Length     : 4")
    print(f"AI Algorithm   : {algorithm_name}")
    print(f"Search Depth   : {MAX_DEPTH}")

    print("\nSymbols:")
    print(f"Player : {PLAYER_SYMBOL}")
    print(f"AI     : {AI_SYMBOL}")

    print("=" * 50)


def handle_player_turn(
    board: Board,
    ui: ConsoleUI
) -> Tuple[int, int]:
    """
    Handle player move.
    """

    while True:

        row, col = ui.get_player_move(board)

        if not board.is_valid_move(row, col):

            ui.show_invalid_move()
            continue

        board.make_move(row, col, PLAYER_SYMBOL)

        return row, col


def handle_ai_turn(
    board: Board,
    ai_agent,
):
    """
    Handle AI move.
    """

    print("\nAI is thinking...")

    start_time = time.perf_counter()

    result = ai_agent.get_best_move(board)

    end_time = time.perf_counter()

    execution_time = end_time - start_time

    if result.best_move is None:
        return None

    row, col = result.best_move

    board.make_move(row, col, AI_SYMBOL)

    print("\n=== AI MOVE INFO ===")
    print(f"Move             : ({row}, {col})")
    print(f"Evaluation Score : {result.evaluation_score}")
    print(f"Explored Nodes   : {result.explored_nodes}")
    print(f"Execution Time   : {execution_time:.6f} seconds")

    return row, col


def main() -> None:
    """
    Main game loop.
    """

    algorithm_name = choose_algorithm()

    board = Board()

    ui = ConsoleUI()

    rules = Rules()

    ai_agent = create_ai(algorithm_name)

    print_game_header(algorithm_name)

    ui.display_board(board)

    while True:

        # =====================================================
        # PLAYER TURN
        # =====================================================

        print("\n--- PLAYER TURN ---")

        player_move = handle_player_turn(board, ui)

        ui.display_board(board)

        if rules.check_winner(
            board=board,
            row=player_move[0],
            col=player_move[1],
            symbol=PLAYER_SYMBOL,
        ):

            ui.show_winner(PLAYER_SYMBOL)
            break

        if rules.check_draw(board):

            ui.show_draw()
            break

        # =====================================================
        # AI TURN
        # =====================================================

        print("\n--- AI TURN ---")

        ai_move = handle_ai_turn(board, ai_agent)

        if ai_move is None:

            ui.show_draw()
            break

        ui.display_board(board)

        if rules.check_winner(
            board=board,
            row=ai_move[0],
            col=ai_move[1],
            symbol=AI_SYMBOL,
        ):

            ui.show_winner(AI_SYMBOL)
            break

        if rules.check_draw(board):

            ui.show_draw()
            break

    print("\nGame Over.")


if __name__ == "__main__":
    main()