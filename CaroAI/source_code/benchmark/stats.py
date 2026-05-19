# benchmark/stats.py

from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Optional


@dataclass(slots=True)
class BenchmarkStats:
    """
    Store benchmark statistics for AI search algorithms.

    Designed for:
    - console reporting
    - CSV/JSON serialization
    - benchmark comparison
    - experiment logging
    """

    algorithm_name: str
    depth: int

    explored_nodes: int
    execution_time: float

    best_move: Optional[tuple[int, int]]
    evaluation_score: int

    def to_dict(self) -> dict:
        """
        Convert benchmark result to dictionary.
        Useful for JSON/CSV export.
        """

        return asdict(self)

    def formatted_time_ms(self) -> float:
        """
        Return execution time in milliseconds.
        """

        return round(self.execution_time * 1000, 3)

    def summary(self) -> str:
        """
        Human-readable benchmark summary.
        """

        move_text = (
            str(self.best_move)
            if self.best_move is not None
            else "None"
        )

        return (
            f"Algorithm      : {self.algorithm_name}\n"
            f"Depth          : {self.depth}\n"
            f"Explored Nodes : {self.explored_nodes}\n"
            f"Execution Time : "
            f"{self.formatted_time_ms()} ms\n"
            f"Best Move      : {move_text}\n"
            f"Evaluation     : {self.evaluation_score}"
        )

    def __str__(self) -> str:
        """
        Pretty print support.
        """

        return self.summary()