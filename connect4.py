"""Connect 4: a two-player console game.

Players take turns dropping pieces into a grid of ROWS x COLUMNS.
The first player to line up WIN_LENGTH pieces in a row, column or
diagonal wins. A full board with no winner is a draw.
"""

from typing import Optional

ROWS = 6
COLUMNS = 7
WIN_LENGTH = 4
EMPTY = " "
PLAYER_ONE = "X"
PLAYER_TWO = "O"
DRAW = "draw"
QUIT = "quit"
QUIT_COMMAND = "q"
YES_ANSWER = "y"
MAX_NAME_LENGTH = 14
DEFAULT_NAMES = {PLAYER_ONE: "Player 1", PLAYER_TWO: "Player 2"}
# (row_step, col_step): right, down, down-right and down-left.
DIRECTIONS = ((0, 1), (1, 0), (1, 1), (1, -1))

Board = list[list[str]]


def create_board() -> Board:
    """Return an empty board as a list of rows."""
    return [[EMPTY] * COLUMNS for _ in range(ROWS)]


def print_board(board: Board) -> None:
    """Print the board with column numbers above it."""
    print()
    print("  " + "   ".join(str(i + 1) for i in range(COLUMNS)))
    for row in board:
        print("|" + "".join(f" {cell} |" for cell in row))
    print("+---" * COLUMNS + "+")
    print()


def is_valid_move(board: Board, col: int) -> bool:
    """Return True if col exists and its top cell is still empty."""
    return 0 <= col < COLUMNS and board[0][col] == EMPTY


def drop_piece(board: Board, col: int, piece: str) -> int:
    """Drop piece into col and return the row where it lands."""
    # Scan from the bottom because pieces fall down.
    for row in range(ROWS - 1, -1, -1):
        if board[row][col] == EMPTY:
            board[row][col] = piece
            return row
    raise ValueError(f"Column {col + 1} is full.")


def is_line_at(board: Board, row: int, col: int,
               step: tuple[int, int], piece: str) -> bool:
    """Return True if WIN_LENGTH pieces run from (row, col) along step."""
    row_step, col_step = step
    for i in range(WIN_LENGTH):
        r = row + row_step * i
        c = col + col_step * i
        if not (0 <= r < ROWS and 0 <= c < COLUMNS):
            return False
        if board[r][c] != piece:
            return False
    return True


def check_winner(board: Board, piece: str) -> bool:
    """Return True if piece has WIN_LENGTH in a row anywhere."""
    for r in range(ROWS):
        for c in range(COLUMNS):
            for step in DIRECTIONS:
                if is_line_at(board, r, c, step, piece):
                    return True
    return False


def is_board_full(board: Board) -> bool:
    """Return True if no column has room left."""
    return all(cell != EMPTY for cell in board[0])


def other_piece(piece: str) -> str:
    """Return the piece belonging to the opposing player."""
    return PLAYER_TWO if piece == PLAYER_ONE else PLAYER_ONE


def invalid_move_message(board: Board, col: int) -> str:
    """Explain why col cannot be played."""
    if not 0 <= col < COLUMNS:
        return f"Column must be between 1 and {COLUMNS}."
    return f"Column {col + 1} is full. Choose another."


def get_player_move(board: Board, name: str, piece: str) -> Optional[int]:
    """Ask until the player gives a playable column (0-based).

    Return None if the player chooses to quit.
    """
    prompt = (f"{name} ({piece}), choose a column (1-{COLUMNS}) "
              f"or {QUIT_COMMAND} to quit: ")
    while True:
        text = input(prompt).strip().lower()
        if text == QUIT_COMMAND:
            return None
        try:
            col = int(text) - 1
        except ValueError:
            print(f"Please enter a number from 1 to {COLUMNS}.")
            continue
        if is_valid_move(board, col):
            return col
        print(invalid_move_message(board, col))


def play_round(names: dict[str, str], first_piece: str) -> str:
    """Play one game and return the winning piece, DRAW or QUIT."""
    board = create_board()
    piece = first_piece
    while True:
        print_board(board)
        col = get_player_move(board, names[piece], piece)
        if col is None:
            return QUIT
        drop_piece(board, col, piece)
        if check_winner(board, piece):
            print_board(board)
            print(f"{names[piece]} ({piece}) wins!")
            return piece
        if is_board_full(board):
            print_board(board)
            print("It's a draw!")
            return DRAW
        piece = other_piece(piece)


def read_name(piece: str) -> str:
    """Ask for a player name, falling back to the default."""
    default = DEFAULT_NAMES[piece]
    text = input(f"Name for {piece} (Enter = {default}): ").strip()
    return text[:MAX_NAME_LENGTH] if text else default


def format_score(names: dict[str, str], scores: dict[str, int]) -> str:
    """Return the running score as one line of text."""
    return (f"Score: {names[PLAYER_ONE]} {scores[PLAYER_ONE]} - "
            f"{scores[PLAYER_TWO]} {names[PLAYER_TWO]} "
            f"(draws: {scores[DRAW]})")


def ask_play_again() -> bool:
    """Return True if the players want another round."""
    answer = input("Play again? (y/n): ")
    return answer.strip().lower() == YES_ANSWER


def main() -> None:
    """Run rounds until the players quit or stop playing."""
    print("=== Connect 4 ===")
    names = {piece: read_name(piece) for piece in (PLAYER_ONE, PLAYER_TWO)}
    scores = {PLAYER_ONE: 0, PLAYER_TWO: 0, DRAW: 0}
    starter = PLAYER_ONE
    while True:
        result = play_round(names, starter)
        if result == QUIT:
            print("Goodbye!")
            return
        scores[result] += 1
        print(format_score(names, scores))
        if not ask_play_again():
            break
        # Alternate the starting player so neither always goes first.
        starter = other_piece(starter)
    print("Thanks for playing!")


if __name__ == "__main__":
    main()
