import unittest
import chess

from src.minimax import MinimaxAI


class MinimaxTests(unittest.TestCase):
    def test_ai_returns_a_legal_move(self):
        board = chess.Board()
        ai = MinimaxAI(depth=2)
        move = ai.choose_move(board)
        self.assertIsNotNone(move)
        self.assertIn(move, board.legal_moves)

    def test_ai_does_not_change_original_board(self):
        board = chess.Board()
        before = board.fen()
        MinimaxAI(depth=2).choose_move(board)
        self.assertEqual(board.fen(), before)

    def test_no_move_in_checkmate_position(self):
        board = chess.Board("7k/6Q1/5K2/8/8/8/8/8 b - - 0 1")
        self.assertTrue(board.is_checkmate())
        self.assertIsNone(MinimaxAI(depth=2).choose_move(board))


if __name__ == "__main__":
    unittest.main()
