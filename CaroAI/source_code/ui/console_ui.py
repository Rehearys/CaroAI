# source_code/ui/console_ui.py

"""
ui/console_ui.py

Console UI for 4-in-a-row Caro game.
"""

from typing import Tuple

from source_code.game.board import Board


class ConsoleUI:
    """
    Simple terminal UI for Caro game.
    """

    # =====================================================
    # DISPLAY BOARD
    # =====================================================

    @staticmethod
    def display_board(board) -> None:
        """
        Print board with coordinates.
        """

        # Support both:
        # - Board object
        # - 2D list board
        if isinstance(board, Board):
            grid = board.grid
            size = board.size
        else:
            grid = board
            size = len(board)

        print("\n")

        # Column indices
        print("    ", end="")

        for col in range(size):
            print(f"{col:2}", end=" ")

        print()

        # Top border
        print("   +" + "---" * size + "+")

        # Rows
        for row in range(size):

            print(f"{row:2} |", end=" ")

            for col in range(size):

                print(
                    f"{grid[row][col]:2}",
                    end=" ",
                )

            print("|")

        # Bottom border
        print("   +" + "---" * size + "+")

        print("\n")

    # =====================================================
    # PLAYER INPUT
    # =====================================================

    @staticmethod
    def get_player_move(board) -> Tuple[int, int]:
        """
        Ask player for move input.
        """

        while True:

            try:
                raw = input(
                    "Enter move (row col): "
                ).strip()

                parts = raw.split()

                if len(parts) != 2:
                    ConsoleUI.show_invalid_input()
                    continue

                row, col = map(int, parts)

                if not board.is_valid_move(row, col):
                    ConsoleUI.show_invalid_move()
                    continue

                return row, col

            except ValueError:
                ConsoleUI.show_invalid_input()

    # =====================================================
    # MESSAGES
    # =====================================================

    @staticmethod
    def show_turn(
        player_symbol: str,
    ) -> None:
        """
        Display current turn.
        """

        print(
            f"\nCurrent turn: "
            f"{player_symbol}"
        )

    @staticmethod
    def show_invalid_move() -> None:
        """
        Invalid move message.
        """

        print(
            "Invalid move. "
            "Cell occupied or out of bounds."
        )

    @staticmethod
    def show_invalid_input() -> None:
        """
        Invalid input message.
        """

        print(
            "Invalid input. "
            "Use format: row col"
        )

    @staticmethod
    def show_winner(
        winner_symbol: str,
    ) -> None:
        """
        Winner message.
        """

        print(
            f"\nPlayer "
            f"'{winner_symbol}' wins!"
        )

    @staticmethod
    def show_player_win() -> None:
        """
        Human player wins.
        """

        print("\nPLAYER WINS!")

    @staticmethod
    def show_ai_win() -> None:
        """
        AI wins.
        """

        print("\nAI WINS!")

    @staticmethod
    def show_draw() -> None:
        """
        Draw message.
        """

        print("\nGame ended in a draw.")

    @staticmethod
    def show_ai_move(
        row: int,
        col: int,
    ) -> None:
        """
        Display AI move.
        """

        print(
            f"\nAI plays at: "
            f"({row}, {col})"
        )

    @staticmethod
    def show_message(
        message: str,
    ) -> None:
        """
        Generic message.
        """

        print(message)

    @staticmethod
    def pause() -> None:
        """
        Pause terminal.
        """

        input(
            "\nPress Enter to continue..."
        )


# =========================================================
# MANUAL TEST
# =========================================================

if __name__ == "__main__":

    board = Board()

    ui = ConsoleUI()

    board.make_move(4, 4, "X")
    board.make_move(4, 5, "O")
    board.make_move(5, 5, "X")

    ui.display_board(board)

    move = ui.get_player_move(board)

    print("Player selected:", move)