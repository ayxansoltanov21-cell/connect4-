# Reflection

The linter reported 44 issues in my original Connect 4 and none in the refactored version. A formatter could have fixed most of the spacing problems, but the changes that mattered most were structural.

**Naming and constants.** I renamed `PrintBoard` and `CheckWin` to `print_board` and `check_winner`, and replaced one-letter names such as `p` and `s` with `piece` and `text`. The magic numbers 6, 7, 4, "X" and "O" became `ROWS`, `COLUMNS`, `WIN_LENGTH`, `PLAYER_ONE` and `PLAYER_TWO`. Changing the board size now means editing one line.

**Smaller functions.** The original ran everything in one 40-line `Play()` function. It is now split into `get_player_move`, `drop_piece`, `play_round` and several small helpers, each under 20 lines with a docstring. I removed the global variables, so state travels through parameters and return values.

**Removing repetition.** The biggest improvement was the win check. Four near-identical nested loops became one helper, `is_line_at`, driven by a `DIRECTIONS` table of (row_step, col_step) pairs. Adding or fixing a direction is now a one-line change.

**Cleanup.** I deleted the unused imports, the unused `debug` variable and the commented-out `print(board)`. I also replaced the bare `except:` with `except ValueError:`, so only genuine parsing errors are caught.

**Verification.** I played six scripted games: horizontal, vertical and diagonal wins, a full-board draw, invalid input with a full column, and a replay with scores. The refactored output was identical to the original's each time.

**What I would still improve.** `play_round` mixes game logic and printing, so a `Board` class would make unit testing easier. Next time I would run `flake8` after every small step rather than at the end.
