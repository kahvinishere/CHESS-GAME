import pygame
import chess

from src.config import BOARD_SIZE, SQUARE_SIZE, WINDOW_WIDTH, WINDOW_HEIGHT, FPS, AI_DEPTH
from src.board_renderer import BoardRenderer
from src.minimax import MinimaxAI


class ChessGame:
    def __init__(self):
        self.renderer = BoardRenderer()
        self.board = chess.Board()
        self.ai = MinimaxAI(depth=AI_DEPTH)
        self.selected_square = None
        self.legal_targets = set()
        self.last_move = None
        self.move_history = []
        self.status = "Your turn (White)"
        self.running = True
        self.ai_thinking = False

    def _square_from_mouse(self, position):
        x, y = position
        if not (0 <= x < BOARD_SIZE and 0 <= y < BOARD_SIZE):
            return None
        file = x // SQUARE_SIZE
        rank = 7 - (y // SQUARE_SIZE)
        return chess.square(file, rank)

    def _select_square(self, square):
        piece = self.board.piece_at(square)
        if piece and piece.color == chess.WHITE and self.board.turn == chess.WHITE:
            self.selected_square = square
            self.legal_targets = {
                move.to_square for move in self.board.legal_moves
                if move.from_square == square
            }
        else:
            self.selected_square = None
            self.legal_targets = set()

    def _try_player_move(self, destination):
        if self.selected_square is None:
            self._select_square(destination)
            return

        candidates = [
            move for move in self.board.legal_moves
            if move.from_square == self.selected_square
            and move.to_square == destination
        ]
        if candidates:
            # If a pawn can promote, select a queen promotion by default.
            move = next((m for m in candidates if m.promotion == chess.QUEEN),
                        candidates[0])
            self._push_move(move)
            self.selected_square = None
            self.legal_targets.clear()
            if not self.board.is_game_over(claim_draw=True):
                self._play_ai()
        else:
            self._select_square(destination)

    def _push_move(self, move):
        self.board.push(move)
        self.move_history.append(move)
        self.last_move = move

    def _play_ai(self):
        if self.board.turn != chess.BLACK or self.board.is_game_over(claim_draw=True):
            self._update_status()
            return
        self.ai_thinking = True
        self._draw()
        move = self.ai.choose_move(self.board)
        self.ai_thinking = False
        if move is not None:
            self._push_move(move)
        self._update_status()

    def _update_status(self):
        if self.board.is_checkmate():
            winner = "White" if self.board.turn == chess.BLACK else "Black"
            self.status = f"Checkmate!\n{winner} wins."
        elif self.board.is_stalemate():
            self.status = "Draw: stalemate"
        elif self.board.is_insufficient_material():
            self.status = "Draw: insufficient material"
        elif self.board.can_claim_fifty_moves() or self.board.can_claim_threefold_repetition():
            self.status = "Draw can be claimed"
        elif self.board.is_check():
            self.status = "Check!"
        else:
            self.status = "Your turn (White)" if self.board.turn else "AI turn (Black)"

    def _new_game(self):
        self.board.reset()
        self.selected_square = None
        self.legal_targets.clear()
        self.last_move = None
        self.move_history.clear()
        self.ai.nodes = 0
        self.ai.cutoffs = 0
        self.status = "Your turn (White)"

    def _undo_move(self):
        if not self.move_history:
            return
        # Undo the AI move and the preceding player move when available.
        self.board.pop()
        self.move_history.pop()
        if self.move_history and self.board.turn == chess.BLACK:
            self.board.pop()
            self.move_history.pop()
        self.last_move = self.move_history[-1] if self.move_history else None
        self.selected_square = None
        self.legal_targets.clear()
        self._update_status()

    def _draw(self):
        self.renderer.draw(
            self.board,
            selected=self.selected_square,
            legal_targets=self.legal_targets,
            last_move=self.last_move,
            status=self.status,
            thinking=self.ai_thinking,
            nodes=self.ai.nodes,
            cutoffs=self.ai.cutoffs,
        )

    def run(self):
        while self.running:
            self.renderer.tick(FPS)
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_r:
                        self._new_game()
                    elif event.key == pygame.K_u:
                        self._undo_move()
                elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    if self.renderer.new_game_rect.collidepoint(event.pos):
                        self._new_game()
                    elif self.renderer.undo_rect.collidepoint(event.pos):
                        self._undo_move()
                    else:
                        square = self._square_from_mouse(event.pos)
                        if square is not None and self.board.turn == chess.WHITE:
                            self._try_player_move(square)

            self._update_status_if_needed()
            self._draw()

        self.renderer.quit()

    def _update_status_if_needed(self):
        if self.board.is_game_over(claim_draw=True):
            self._update_status()
