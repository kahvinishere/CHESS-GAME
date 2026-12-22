# Window and board settings
BOARD_SIZE = 640
SQUARE_SIZE = BOARD_SIZE // 8
PANEL_WIDTH = 260
WINDOW_WIDTH = BOARD_SIZE + PANEL_WIDTH
WINDOW_HEIGHT = BOARD_SIZE

FPS = 60
AI_DEPTH = 3

# Colors: RGB
LIGHT_SQUARE = (238, 238, 210)
DARK_SQUARE = (118, 150, 86)
BACKGROUND = (32, 35, 40)
PANEL_BACKGROUND = (42, 46, 52)
TEXT = (238, 238, 238)
MUTED_TEXT = (180, 185, 190)
SELECTED = (246, 246, 105)
LEGAL_MOVE = (70, 110, 60)
LAST_MOVE = (205, 210, 90)
CHECK = (210, 65, 65)
BUTTON = (68, 105, 145)
BUTTON_HOVER = (85, 130, 175)

# Unicode chess symbols are intentionally avoided so the UI works with
# the default fonts available on most macOS installations.
PIECE_LETTERS = {
    "K": "K", "Q": "Q", "R": "R", "B": "B", "N": "N", "P": "P"
}
