"""
benchmark/reporter.py

Utilities for displaying benchmark results of:
- Minimax
- Alpha-Beta Pruning

Goals:
- Clean console output
- Easy comparison between algorithms
- Suitable for project reports and debugging
"""

from __future__ import annotations

from typing import List, Dict

from source_code.benchmark.stats import BenchmarkStats


class BenchmarkReporter:
    """
    Print benchmark results in formatted tables.
    """

    @staticmethod
    def print_benchmark_table(results: List[BenchmarkStats]) -> None:
        """
        Print a formatted benchmark table.

        Parameters
        ----------
        results : List[BenchmarkStats]
            Benchmark results to display.
        """

        if not results:
            print("No benchmark results available.")
            return

        header = (
            f"{'Algorithm':<15}"
            f"{'Depth':<8}"
            f"{'Nodes':<15}"
            f"{'Time (ms)':<15}"
            f"{'Score':<12}"
            f"{'Best Move':<15}"
        )

        separator = "-" * len(header)

        print("\n=== BENCHMARK RESULTS ===")
        print(separator)
        print(header)
        print(separator)

        for stat in results:
            move_text = (
                f"({stat.best_move[0]}, {stat.best_move[1]})"
                if stat.best_move is not None
                else "None"
            )

            time_ms = stat.execution_time * 1000

            print(
                f"{stat.algorithm_name:<15}"
                f"{stat.depth:<8}"
                f"{stat.explored_nodes:<15}"
                f"{time_ms:<15.3f}"
                f"{stat.evaluation_score:<12}"
                f"{move_text:<15}"
            )

        print(separator)

    @staticmethod
    def compare_algorithms(results: List[BenchmarkStats]) -> None:
        """
        Compare Minimax and Alpha-Beta results.

        The comparison focuses on:
        - explored nodes
        - execution time
        - best move consistency

        Parameters
        ----------
        results : List[BenchmarkStats]
            Benchmark results from multiple algorithms.
        """

        if len(results) < 2:
            print("Need at least 2 benchmark results for comparison.")
            return

        grouped_results: Dict[int, List[BenchmarkStats]] = {}

        # Group by depth
        for stat in results:
            grouped_results.setdefault(stat.depth, []).append(stat)

        print("\n=== ALGORITHM COMPARISON ===")

        for depth, stats_list in grouped_results.items():
            if len(stats_list) < 2:
                continue

            print(f"\nDepth = {depth}")

            minimax_stat = None
            alphabeta_stat = None

            for stat in stats_list:
                name = stat.algorithm_name.lower()

                if "minimax" in name:
                    minimax_stat = stat

                elif "alpha" in name:
                    alphabeta_stat = stat

            if minimax_stat is None or alphabeta_stat is None:
                print("Missing Minimax or Alpha-Beta result.")
                continue

            BenchmarkReporter._print_comparison_block(
                minimax_stat,
                alphabeta_stat,
            )

    @staticmethod
    def _print_comparison_block(
        minimax_stat: BenchmarkStats,
        alphabeta_stat: BenchmarkStats,
    ) -> None:
        """
        Print detailed comparison between two algorithms.
        """

        node_reduction = (
            (
                minimax_stat.explored_nodes
                - alphabeta_stat.explored_nodes
            )
            / minimax_stat.explored_nodes
            * 100
            if minimax_stat.explored_nodes > 0
            else 0.0
        )

        time_reduction = (
            (
                minimax_stat.execution_time
                - alphabeta_stat.execution_time
            )
            / minimax_stat.execution_time
            * 100
            if minimax_stat.execution_time > 0
            else 0.0
        )

        same_move = (
            minimax_stat.best_move == alphabeta_stat.best_move
        )

        print("-" * 60)

        print(
            f"Minimax Nodes     : {minimax_stat.explored_nodes}"
        )
        print(
            f"Alpha-Beta Nodes  : {alphabeta_stat.explored_nodes}"
        )
        print(
            f"Node Reduction    : {node_reduction:.2f}%"
        )

        print()

        print(
            f"Minimax Time      : "
            f"{minimax_stat.execution_time * 1000:.3f} ms"
        )
        print(
            f"Alpha-Beta Time   : "
            f"{alphabeta_stat.execution_time * 1000:.3f} ms"
        )
        print(
            f"Time Reduction    : {time_reduction:.2f}%"
        )

        print()

        print(
            f"Minimax Best Move : {minimax_stat.best_move}"
        )
        print(
            f"Alpha-Beta Move   : {alphabeta_stat.best_move}"
        )

        print(
            f"Same Decision     : {same_move}"
        )

        print("-" * 60)


# -------------------------------------------------------------------
# Example Usage
# -------------------------------------------------------------------

if __name__ == "__main__":

    sample_results = [
        BenchmarkStats(
            algorithm_name="Minimax",
            depth=3,
            explored_nodes=18234,
            execution_time=0.842,
            best_move=(4, 4),
            evaluation_score=1200,
        ),
        BenchmarkStats(
            algorithm_name="AlphaBeta",
            depth=3,
            explored_nodes=6241,
            execution_time=0.221,
            best_move=(4, 4),
            evaluation_score=1200,
        ),
        BenchmarkStats(
            algorithm_name="Minimax",
            depth=4,
            explored_nodes=91244,
            execution_time=4.112,
            best_move=(5, 4),
            evaluation_score=1800,
        ),
        BenchmarkStats(
            algorithm_name="AlphaBeta",
            depth=4,
            explored_nodes=18112,
            execution_time=0.942,
            best_move=(5, 4),
            evaluation_score=1800,
        ),
    ]

    BenchmarkReporter.print_benchmark_table(sample_results)

    BenchmarkReporter.compare_algorithms(sample_results)