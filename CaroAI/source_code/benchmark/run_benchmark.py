"""
benchmark/run_benchmark.py

Run benchmark tests for:
- Minimax
- Alpha-Beta
"""

from __future__ import annotations

import time

# =========================================================
# BENCHMARK DEPTH SETTINGS
# =========================================================

# IMPORTANT:
# Minimax depth must stay low because:
# complexity grows exponentially.
#
# Recommended:
#   Minimax    : 1-2
#   AlphaBeta  : 3-4

MINIMAX_DEPTH = 3

ALPHABETA_DEPTH = 3

# =========================================================
# GAME IMPORTS
# =========================================================

from source_code.game.board import Board

# =========================================================
# AI IMPORTS
# =========================================================

from source_code.ai.minimax import MinimaxAI
from source_code.ai.alpha_beta import AlphaBetaAI

# =========================================================
# BENCHMARK IMPORTS
# =========================================================

from source_code.benchmark.stats import BenchmarkStats
from source_code.benchmark.reporter import BenchmarkReporter

# =========================================================
# TEST IMPORTS
# =========================================================

from source_code.tests.test_positions import TEST_CASES


# =========================================================
# LOAD BOARD FROM TEST STATE
# =========================================================

def create_board_from_state(
    board_state,
) -> Board:
    """
    Convert 2D list into Board object.
    """

    board = Board()

    for row in range(board.size):

        for col in range(board.size):

            value = board_state[row][col]

            if value != 0:

                board.make_move(
                    row,
                    col,
                    value,
                )

    return board


# =========================================================
# RUN MINIMAX BENCHMARK
# =========================================================

def benchmark_minimax(
    board: Board,
) -> BenchmarkStats:
    """
    Run Minimax benchmark.
    """

    ai = MinimaxAI(
        depth=MINIMAX_DEPTH
    )

    start_time = time.perf_counter()

    result = ai.get_best_move(board)

    end_time = time.perf_counter()

    return BenchmarkStats(
        algorithm_name="Minimax",
        depth=MINIMAX_DEPTH,
        explored_nodes=result.explored_nodes,
        execution_time=end_time - start_time,
        best_move=result.best_move,
        evaluation_score=result.evaluation_score,
    )


# =========================================================
# RUN ALPHA-BETA BENCHMARK
# =========================================================

def benchmark_alphabeta(
    board: Board,
) -> BenchmarkStats:
    """
    Run Alpha-Beta benchmark.
    """

    ai = AlphaBetaAI(
        depth=ALPHABETA_DEPTH
    )

    start_time = time.perf_counter()

    result = ai.get_best_move(board)

    end_time = time.perf_counter()

    return BenchmarkStats(
        algorithm_name="AlphaBeta",
        depth=ALPHABETA_DEPTH,
        explored_nodes=result.explored_nodes,
        execution_time=end_time - start_time,
        best_move=result.best_move,
        evaluation_score=result.evaluation_score,
    )


# =========================================================
# VALIDATE TEST CASE
# =========================================================

def validate_test_case(
    test_name: str,
    test_data: dict,
) -> bool:
    """
    Validate test structure before running.
    """

    required_keys = [
        "board",
    ]

    for key in required_keys:

        if key not in test_data:

            print(
                f"[ERROR] "
                f"{test_name} missing key: {key}"
            )

            return False

    board = test_data["board"]

    if not isinstance(board, list):

        print(
            f"[ERROR] "
            f"{test_name} board is not a list."
        )

        return False

    return True


# =========================================================
# RUN SINGLE TEST
# =========================================================

def run_single_test(
    test_name: str,
    test_data: dict,
) -> list[BenchmarkStats]:
    """
    Run benchmark for one test case.
    """

    print("\n" + "=" * 60)

    print(f"TEST CASE: {test_name}")

    print("=" * 60)

    # -----------------------------------------------------
    # VALIDATION
    # -----------------------------------------------------

    if not validate_test_case(
        test_name,
        test_data,
    ):
        return []

    # -----------------------------------------------------
    # DESCRIPTION
    # -----------------------------------------------------

    if "description" in test_data:

        print(
            f"\nDescription:\n"
            f"{test_data['description']}"
        )

    # -----------------------------------------------------
    # EXPECTED MOVE
    # -----------------------------------------------------

    if "expected_move" in test_data:

        print(
            f"\nExpected Move: "
            f"{test_data['expected_move']}"
        )

    # -----------------------------------------------------
    # CREATE BOARD
    # -----------------------------------------------------

    board = create_board_from_state(
        test_data["board"]
    )

    # -----------------------------------------------------
    # RUN MINIMAX
    # -----------------------------------------------------

    print("\nRunning Minimax...")

    try:

        minimax_result = benchmark_minimax(
            board.copy()
        )

    except KeyboardInterrupt:

        print(
            "\n[INTERRUPTED] "
            "Minimax manually stopped."
        )

        return []

    except Exception as error:

        print(
            f"\n[ERROR] "
            f"Minimax failed: {error}"
        )

        return []

    # -----------------------------------------------------
    # RUN ALPHA-BETA
    # -----------------------------------------------------

    print("Running Alpha-Beta...")

    try:

        alphabeta_result = benchmark_alphabeta(
            board.copy()
        )

    except KeyboardInterrupt:

        print(
            "\n[INTERRUPTED] "
            "Alpha-Beta manually stopped."
        )

        return [minimax_result]

    except Exception as error:

        print(
            f"\n[ERROR] "
            f"Alpha-Beta failed: {error}"
        )

        return [minimax_result]

    # -----------------------------------------------------
    # DISPLAY RESULTS
    # -----------------------------------------------------

    BenchmarkReporter.print_benchmark_table(
        [
            minimax_result,
            alphabeta_result,
        ]
    )

    BenchmarkReporter.compare_algorithms(
        [
            minimax_result,
            alphabeta_result,
        ]
    )

    return [
        minimax_result,
        alphabeta_result,
    ]


# =========================================================
# MAIN
# =========================================================

def main() -> None:
    """
    Main benchmark loop.
    """

    all_results = []

    print("\n" + "=" * 60)

    print("AI CARO BENCHMARK")

    print("=" * 60)

    print(
        f"\nMinimax Depth     : "
        f"{MINIMAX_DEPTH}"
    )

    print(
        f"Alpha-Beta Depth  : "
        f"{ALPHABETA_DEPTH}"
    )

    # =====================================================
    # RUN ALL TEST CASES
    # =====================================================

    for test_name, test_data in TEST_CASES.items():

        results = run_single_test(
            test_name,
            test_data,
        )

        all_results.extend(results)

    # =====================================================
    # FINAL SUMMARY
    # =====================================================

    print("\n")

    print("=" * 60)

    print("FINAL SUMMARY")

    print("=" * 60)

    if all_results:

        BenchmarkReporter.print_benchmark_table(
            all_results
        )

    else:

        print(
            "No benchmark results collected."
        )


# =========================================================
# ENTRY POINT
# =========================================================

if __name__ == "__main__":

    main()