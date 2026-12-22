import unittest
import chess

from src.evaluation import evaluate_board


class EvaluationTests(unittest.TestCase):
    def test_starting_position_is_balanced(self):
        self.assertEqual(evaluate_board(chess.Board()), 0)

    def test_white_up_a_queen_has_positive_score(self):
        board = chess.Board()
        board.remove_piece_at(chess.D8)
        self.assertGreater(evaluate_board(board), 800)

    def test_black_up_a_queen_has_negative_score(self):
        board = chess.Board()
        board.remove_piece_at(chess.D1)
        self.assertLess(evaluate_board(board), -800)


if __name__ == "__main__":
    unittest.main()
