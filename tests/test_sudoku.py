import unittest
import sudoku


class TestSudoku(unittest.TestCase):
    def test_solution_is_valid(self):
        self.assertTrue(sudoku.is_complete(sudoku.SOLUTION))
        for r in range(9):
            self.assertEqual(sorted(sudoku.SOLUTION[r]), list(range(1, 10)))
            self.assertEqual(sorted(sudoku.SOLUTION[i][r] for i in range(9)), list(range(1, 10)))
        for br in range(3):
            for bc in range(3):
                cells = [sudoku.SOLUTION[br*3+i][bc*3+j] for i in range(3) for j in range(3)]
                self.assertEqual(sorted(cells), list(range(1, 10)))

    def test_puzzle_is_consistent_with_solution(self):
        for r in range(9):
            for c in range(9):
                if sudoku.PUZZLE[r][c] != 0:
                    self.assertEqual(sudoku.PUZZLE[r][c], sudoku.SOLUTION[r][c])

    def test_valid_placement(self):
        board = [row[:] for row in sudoku.PUZZLE]
        self.assertTrue(sudoku.is_valid_placement(board, 0, 2, 4))
        self.assertFalse(sudoku.is_valid_placement(board, 0, 2, 5))

    def test_play_places_moves(self):
        inputs = iter(["1 3 4", "2 1 6", "quit"])
        out = []
        board = sudoku.play(input_fn=lambda prompt: next(inputs), print_fn=out.append)
        self.assertEqual(board[0][2], 4)
        self.assertEqual(board[1][0], 6)

    def test_play_quit(self):
        out = []
        sudoku.play(input_fn=lambda prompt: "quit", print_fn=out.append)
        self.assertTrue(any("Game ended" in line for line in out))

    def test_play_rejects_invalid_move(self):
        inputs = iter(["1 3 5", "quit"])
        out = []
        board = sudoku.play(input_fn=lambda prompt: next(inputs), print_fn=out.append)
        self.assertEqual(board[0][2], 0)


if __name__ == "__main__":
    unittest.main()
