"""A simple terminal Sudoku game."""
import random

SIZE = 9
BOX = 3

# A valid puzzle with blanks (0 = empty).
PUZZLE = [
    [5, 3, 0, 0, 7, 0, 0, 0, 0],
    [6, 0, 0, 1, 9, 5, 0, 0, 0],
    [0, 9, 8, 0, 0, 0, 0, 6, 0],
    [8, 0, 0, 0, 6, 0, 0, 0, 3],
    [4, 0, 0, 8, 0, 3, 0, 0, 1],
    [7, 0, 0, 0, 2, 0, 0, 0, 6],
    [0, 6, 0, 0, 0, 0, 2, 8, 0],
    [0, 0, 0, 4, 1, 9, 0, 0, 5],
    [0, 0, 0, 0, 8, 0, 0, 7, 9],
]

SOLUTION = [
    [5, 3, 4, 6, 7, 8, 9, 1, 2],
    [6, 7, 2, 1, 9, 5, 3, 4, 8],
    [1, 9, 8, 3, 4, 2, 5, 6, 7],
    [8, 5, 9, 7, 6, 1, 4, 2, 3],
    [4, 2, 6, 8, 5, 3, 7, 9, 1],
    [7, 1, 3, 9, 2, 4, 8, 5, 6],
    [9, 6, 1, 5, 3, 7, 2, 8, 4],
    [2, 8, 7, 4, 1, 9, 6, 3, 5],
    [3, 4, 5, 2, 8, 6, 1, 7, 9],
]


def is_valid_placement(board, row, col, num):
    for i in range(SIZE):
        if board[row][i] == num or board[i][col] == num:
            return False
    br, bc = (row // BOX) * BOX, (col // BOX) * BOX
    for r in range(br, br + BOX):
        for c in range(bc, bc + BOX):
            if board[r][c] == num:
                return False
    return True


def is_complete(board):
    return all(board[r][c] != 0 for r in range(SIZE) for c in range(SIZE))


def is_solved(board):
    return is_complete(board) and all(
        board[r][c] == SOLUTION[r][c] for r in range(SIZE) for c in range(SIZE)
    )


def render(board, title="SUDOKU"):
    import os
    color = os.environ.get("NO_COLOR") is None
    def paint(text, code):
        return f"\033[{code}m{text}\033[0m" if color else text
    lines = []
    width = 9 * 3 + 2
    border = "\u2500" * 9 + "\u252C" + "\u2500" * 9 + "\u252C" + "\u2500" * 9
    header = "\u2554" + "\u2500" * (width + 2) + "\u2557"
    lines.append(paint(header, "1;36"))
    lines.append(paint("\u2551", "1;36") + " " + paint(f"{title:^{width}}", "1;33") + " " + paint("\u2551", "1;36"))
    lines.append(paint("\u255A" + "\u2500" * (width + 2) + "\u255D", "1;36"))
    for r in range(SIZE):
        if r % BOX == 0:
            lines.append(paint("\u251C" + "\u2500" * 9 + "\u253C" + "\u2500" * 9 + "\u253C" + "\u2500" * 9 + "\u2524", "1;36"))
        cells = []
        for c in range(SIZE):
            if c % BOX == 0:
                cells.append(paint("\u2503", "1;36"))
            val = board[r][c]
            if val == 0:
                cells.append(paint(" \u00B7 ", "2"))
            else:
                cells.append(paint(f" {val} ", "1;32" if val == SOLUTION[r][c] else "1;31"))
        lines.append(paint("\u2503", "1;36") + "".join(cells[1:]) + paint("\u2503", "1;36"))
    lines.append(paint("\u2514" + "\u2500" * 9 + "\u2534" + "\u2500" * 9 + "\u2534" + "\u2500" * 9 + "\u2518", "1;36"))
    filled = sum(1 for r in range(SIZE) for c in range(SIZE) if board[r][c] != 0)
    lines.append(paint(f"Progress: {filled}/81", "2"))
    return "\n".join(lines)


def play(board=None, input_fn=input, print_fn=print):
    board = [row[:] for row in (board if board is not None else PUZZLE)]
    print_fn(render(board))
    while True:
        if is_solved(board):
            print_fn("You solved the puzzle!")
            return board
        move = input_fn("Enter move 'r c n' (row col number, 1-indexed) or 'quit': ").strip()
        if move.lower() == "quit":
            print_fn("Game ended.")
            return board
        try:
            r, c, n = map(int, move.split())
            r -= 1; c -= 1
            if board[r][c] != 0:
                print_fn("Cell already filled.")
                continue
            if n < 1 or n > 9:
                print_fn("Number must be 1-9.")
                continue
            if not is_valid_placement(board, r, c, n):
                print_fn("Invalid placement.")
                continue
            board[r][c] = n
        except (ValueError, IndexError):
            print_fn("Invalid input. Use 'r c n'.")
            continue
        print_fn(render(board))


def main():
    play()


if __name__ == "__main__":
    main()
