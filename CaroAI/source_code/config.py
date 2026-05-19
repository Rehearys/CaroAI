"""
config.py
----------

Centralized configuration file for the AI Caro (4-In-A-Row) project.

Purpose:
- Store all global constants in one place
- Make tuning easier
- Avoid magic numbers across the codebase
- Improve readability and maintainability
"""

from typing import Final


# ============================================================
# BOARD CONFIGURATION
# ============================================================

# Board dimension (9x9 board)
BOARD_SIZE: Final[int] = 9

# Number of consecutive pieces required to win
WIN_LENGTH: Final[int] = 4


# ============================================================
# CELL STATES
# ============================================================

# Empty cell on the board
EMPTY_CELL: Final[int] = 0

# Human player symbol
PLAYER_SYMBOL: Final[int] = 1

# AI player symbol
AI_SYMBOL: Final[int] = -1


# ============================================================
# SEARCH CONFIGURATION
# ============================================================

# Maximum search depth for Minimax / Alpha-Beta
#
# Recommended:
#   Minimax     : 3-4
#   Alpha-Beta  : 5-6
MAX_DEPTH: Final[int] = 4


# ============================================================
# TERMINAL SCORES
# ============================================================

# AI wins
SCORE_WIN: Final[int] = 100_000

# AI loses
SCORE_LOSE: Final[int] = -100_000

# Draw state
SCORE_DRAW: Final[int] = 0


# ============================================================
# HEURISTIC SCORES
# ============================================================

# Single piece development score
#
# Purpose:
# Encourage AI to build connected structures
# instead of placing isolated random moves.
SCORE_ONE: Final[int] = 10


# Open two:
#   _ X X _
#
# Purpose:
# Early-stage structure building.
SCORE_OPEN_TWO: Final[int] = 100


# Open three / near win:
#   _ X X X _
#
# Purpose:
# Extremely dangerous pattern in 4-in-a-row.
# Usually requires immediate response.
SCORE_OPEN_THREE: Final[int] = 1_000


# Near win score
#
# Used for:
#   X X X _
#   X X _ X
#   X _ X X
#
# In 4-in-a-row, these patterns are highly critical.
SCORE_NEAR_WIN: Final[int] = 5_000


# ============================================================
# EVALUATION TUNING
# ============================================================

# Defensive multiplier
#
# Purpose:
# Make AI slightly prefer blocking opponent threats.
#
# Example:
# opponent_score *= DEFENSE_WEIGHT
DEFENSE_WEIGHT: Final[float] = 1.1


# Center control bonus weight
#
# Encourages moves near the center of the board.
CENTER_WEIGHT: Final[int] = 5


# ============================================================
# MOVE GENERATION
# ============================================================

# Radius for nearby move generation
#
# Only generate candidate moves near existing pieces.
#
# Example:
# radius = 2 means checking:
#   [-2, -1, 0, 1, 2]
# around occupied cells.
MOVE_RADIUS: Final[int] = 2


# ============================================================
# DEBUG / BENCHMARK
# ============================================================

# Enable verbose debug logs
DEBUG_MODE: Final[bool] = False

# Number of benchmark repetitions
BENCHMARK_RUNS: Final[int] = 20