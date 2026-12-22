import chess
from src.evaluation import evaluate_board


class MinimaxAI:
    """Minimax search with alpha-beta pruning and basic move ordering."""

    MATE_SCORE = 100_000

    def __init__(self, depth: int = 3):
        if depth < 1:
            raise ValueError("Search depth must be at least 1.")
        self.depth = depth
        self.nodes = 0
        self.cutoffs = 0

    @staticmethod
    def _move_order_score(board: chess.Board, move: chess.Move) -> int:
        # Search captures first (MVV-LVA-inspired ordering), then promotions.
        score = 0
        if board.is_capture(move):
            victim = board.piece_at(move.to_square)
            attacker = board.piece_at(move.from_square)
            victim_value = 100 if victim is None else {
                chess.PAWN: 100, chess.KNIGHT: 320, chess.BISHOP: 330,
                chess.ROOK: 500, chess.QUEEN: 900, chess.KING: 20_000
            }[victim.piece_type]
            attacker_value = 100 if attacker is None else {
                chess.PAWN: 100, chess.KNIGHT: 320, chess.BISHOP: 330,
                chess.ROOK: 500, chess.QUEEN: 900, chess.KING: 20_000
            }[attacker.piece_type]
            score += 10_000 + victim_value - attacker_value // 10
        if move.promotion:
            score += 8_000 + move.promotion
        return score

    def _ordered_moves(self, board: chess.Board):
        return sorted(
            board.legal_moves,
            key=lambda move: self._move_order_score(board, move),
            reverse=True,
        )

    def _minimax(self, board: chess.Board, depth: int,
                 alpha: float, beta: float, maximizing: bool) -> int:
        self.nodes += 1

        if depth == 0 or board.is_game_over(claim_draw=True):
            return evaluate_board(board)

        if maximizing:
            best_score = -float("inf")
            for move in self._ordered_moves(board):
                board.push(move)
                score = self._minimax(board, depth - 1, alpha, beta, False)
                board.pop()
                best_score = max(best_score, score)
                alpha = max(alpha, best_score)
                if beta <= alpha:
                    self.cutoffs += 1
                    break
            return int(best_score)

        best_score = float("inf")
        for move in self._ordered_moves(board):
            board.push(move)
            score = self._minimax(board, depth - 1, alpha, beta, True)
            board.pop()
            best_score = min(best_score, score)
            beta = min(beta, best_score)
            if beta <= alpha:
                self.cutoffs += 1
                break
        return int(best_score)

    def choose_move(self, board: chess.Board):
        """Choose the best legal move for the side currently to move."""
        legal_moves = list(board.legal_moves)
        if not legal_moves:
            return None

        self.nodes = 0
        self.cutoffs = 0
        maximizing = board.turn == chess.WHITE
        best_move = None
        best_score = -float("inf") if maximizing else float("inf")
        alpha, beta = -float("inf"), float("inf")

        for move in self._ordered_moves(board):
            board.push(move)
            score = self._minimax(
                board, self.depth - 1, alpha, beta, not maximizing
            )
            board.pop()

            if maximizing and score > best_score:
                best_score, best_move = score, move
                alpha = max(alpha, best_score)
            elif not maximizing and score < best_score:
                best_score, best_move = score, move
                beta = min(beta, best_score)

        return best_move
