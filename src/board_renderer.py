from pathlib import Path
import pygame
import chess

from src.config import (
    BOARD_SIZE, SQUARE_SIZE, PANEL_WIDTH, WINDOW_WIDTH, WINDOW_HEIGHT,
    LIGHT_SQUARE, DARK_SQUARE, BACKGROUND, PANEL_BACKGROUND, TEXT,
    MUTED_TEXT, SELECTED, LEGAL_MOVE, LAST_MOVE, CHECK, BUTTON,
    BUTTON_HOVER, PIECE_LETTERS,
)


class BoardRenderer:
    def __init__(self):
        pygame.init()
        pygame.display.set_caption(" CHESS MASTER ")
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        self.clock = pygame.time.Clock()
        self.font_piece = pygame.font.SysFont("Arial", 42, bold=True)
        self.piece_images = self.load_piece_images()
        self.font_large = pygame.font.SysFont("Arial", 26, bold=True)
        self.font = pygame.font.SysFont("Arial", 19)
        self.font_small = pygame.font.SysFont("Arial", 15)
        self.new_game_rect = pygame.Rect(BOARD_SIZE + 25, 440, PANEL_WIDTH - 50, 42)
        self.undo_rect = pygame.Rect(BOARD_SIZE + 25, 492, PANEL_WIDTH - 50, 42)

    def load_piece_images(self):
        asset_path = (
            Path(__file__).resolve().parent.parent
            / "assets"
            / "pieces"
        )
    
        piece_names = {
            "K": "white_king",
            "Q": "white_queen",
            "R": "white_rook",
            "B": "white_bishop",
            "N": "white_knight",
            "P": "white_pawn",
    
            "k": "black_king",
            "q": "black_queen",
            "r": "black_rook",
            "b": "black_bishop",
            "n": "black_knight",
            "p": "black_pawn",
        }
    
        images = {}
    
        for symbol, filename in piece_names.items():
            image_path = asset_path / f"{filename}.png"
    
            image = pygame.image.load(
                str(image_path)
            ).convert_alpha()
    
            images[symbol] = pygame.transform.smoothscale(
                image,
                (SQUARE_SIZE - 12, SQUARE_SIZE - 12)
            )
    
        return images

    def _text(self, text, x, y, color=TEXT, font=None):
        surface = (font or self.font).render(str(text), True, color)
        self.screen.blit(surface, (x, y))

    def draw(self, board, selected=None, legal_targets=None,
             last_move=None, status="", thinking=False, nodes=0, cutoffs=0):
        self.screen.fill(BACKGROUND)
        legal_targets = legal_targets or set()

        for row in range(8):
            for col in range(8):
                square = chess.square(col, 7 - row)
                rect = pygame.Rect(col * SQUARE_SIZE, row * SQUARE_SIZE,
                                   SQUARE_SIZE, SQUARE_SIZE)
                color = LIGHT_SQUARE if (row + col) % 2 == 0 else DARK_SQUARE
                pygame.draw.rect(self.screen, color, rect)

                if last_move and square in (last_move.from_square, last_move.to_square):
                    overlay = pygame.Surface((SQUARE_SIZE, SQUARE_SIZE), pygame.SRCALPHA)
                    overlay.fill((*LAST_MOVE, 95))
                    self.screen.blit(overlay, rect.topleft)

                if selected == square:
                    overlay = pygame.Surface((SQUARE_SIZE, SQUARE_SIZE), pygame.SRCALPHA)
                    overlay.fill((*SELECTED, 110))
                    self.screen.blit(overlay, rect.topleft)

                if square in legal_targets:
                    center = rect.center
                    pygame.draw.circle(self.screen, LEGAL_MOVE, center, 10)

                piece = board.piece_at(square)

                if piece:
                    image = self.piece_images[piece.symbol()]

                    image_rect = image.get_rect(
                        center=rect.center
                    )

                    self.screen.blit(image, image_rect)

        # Highlight the checked king.
        if board.is_check():
            king_square = board.king(board.turn)
            if king_square is not None:
                file = chess.square_file(king_square)
                row = 7 - chess.square_rank(king_square)
                pygame.draw.rect(self.screen, CHECK,
                                 (file * SQUARE_SIZE, row * SQUARE_SIZE,
                                  SQUARE_SIZE, SQUARE_SIZE), 5)

        # Board coordinates.
        for i in range(8):
            self._text(chr(ord("a") + i), i * SQUARE_SIZE + 5,
                       BOARD_SIZE - 21, (50, 50, 50), self.font_small)
            self._text(str(8 - i), 4, i * SQUARE_SIZE + 3,
                       (50, 50, 50), self.font_small)

        panel = pygame.Rect(BOARD_SIZE, 0, PANEL_WIDTH, WINDOW_HEIGHT)
        pygame.draw.rect(self.screen, PANEL_BACKGROUND, panel)
        x = BOARD_SIZE + 25
        self._text("CHESS AI", x, 28, TEXT, self.font_large)
        self._text("Minimax + Alpha-Beta", x, 66, MUTED_TEXT, self.font_small)
        pygame.draw.line(self.screen, (85, 90, 98), (x, 100),
                         (WINDOW_WIDTH - 25, 100), 1)

        self._text("YOU", x, 125, TEXT, self.font)
        self._text("White", x + 100, 125, MUTED_TEXT, self.font)
        self._text("AI", x, 160, TEXT, self.font)
        self._text("Black", x + 100, 160, MUTED_TEXT, self.font)

        self._text("GAME STATUS", x, 215, MUTED_TEXT, self.font_small)
        lines = status.split("\n") if status else ["Your turn"]
        for index, line in enumerate(lines[:3]):
            self._text(line, x, 240 + index * 25, TEXT, self.font)

        self._text("AI SEARCH", x, 330, MUTED_TEXT, self.font_small)
        self._text("Depth: 3", x, 355, TEXT, self.font)
        self._text(f"Nodes: {nodes:,}", x, 380, TEXT, self.font_small)
        self._text(f"Pruning cutoffs: {cutoffs:,}", x, 402, TEXT, self.font_small)
        if thinking:
            self._text("AI is thinking...", x, 420, (245, 205, 90), self.font_small)

        self._draw_button(self.new_game_rect, "New Game")
        self._draw_button(self.undo_rect, "Undo Move")
        self._text("Click a piece, then a square.", x, 565, MUTED_TEXT, self.font_small)
        self._text("Press R: restart | U: undo", x, 588, MUTED_TEXT, self.font_small)
        self._text("Promotion: Queen", x, 611, MUTED_TEXT, self.font_small)

        pygame.display.flip()

    def _draw_button(self, rect, label):
        color = BUTTON_HOVER if rect.collidepoint(pygame.mouse.get_pos()) else BUTTON
        pygame.draw.rect(self.screen, color, rect, border_radius=7)
        text = self.font.render(label, True, TEXT)
        self.screen.blit(text, text.get_rect(center=rect.center))

    def tick(self, fps=60):
        self.clock.tick(fps)

    def quit(self):
        pygame.quit()
