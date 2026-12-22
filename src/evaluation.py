import chess

# Material values in centipawn-like units.
PIECE_VALUES = {
    chess.PAWN: 100,
    chess.KNIGHT: 320,
    chess.BISHOP: 330,
    chess.ROOK: 500,
    chess.QUEEN: 900,
    chess.KING: 0,
}


def _center_bonus(square: chess.Square) -> float:
    file_distance = abs(chess.square_file(square) - 3.5)
    rank_distance = abs(chess.square_rank(square) - 3.5)
    return 3.5 - (file_distance + rank_distance) / 2


def evaluate_board(board: chess.Board) -> int:
    """Return a score from White's perspective; positive favors White."""
    if board.is_checkmate():
        # The side to move is checkmated.
        return -100_000 if board.turn == chess.WHITE else 100_000

    if (board.is_stalemate() or board.is_insufficient_material()
            or board.can_claim_threefold_repetition()
            or board.can_claim_fifty_moves()):
        return 0

    score = 0
    for square, piece in board.piece_map().items():
        value = PIECE_VALUES[piece.piece_type]
        center = _center_bonus(square)

        # Simple positional terms. Values are intentionally modest compared
        # with material so the engine does not sacrifice pieces for activity.
        positional = 0
        if piece.piece_type == chess.PAWN:
            advance = chess.square_rank(square) if piece.color else 7 - chess.square_rank(square)
            positional += advance * 7
            positional += center * 2
        elif piece.piece_type in (chess.KNIGHT, chess.BISHOP):
            positional += center * (12 if piece.piece_type == chess.KNIGHT else 7)
        elif piece.piece_type == chess.ROOK:
            advance = chess.square_rank(square) if piece.color else 7 - chess.square_rank(square)
            positional += advance * 2

        piece_score = value + positional
        score += piece_score if piece.color == chess.WHITE else -piece_score

    return int(score)
