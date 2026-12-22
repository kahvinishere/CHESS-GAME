# Chess AI – Minimax + Alpha-Beta Pruning

A desktop chess game built with Python and Pygame. The human plays White and the AI plays Black. The chess rules and legal move generation are provided by `python-chess`; the search algorithm and evaluation function are implemented in this project.

## Features

- Pygame chessboard interface with click-to-move controls.
- Legal move highlighting and last-move highlighting.
- Check, checkmate, stalemate and draw-state display.
- Minimax search with configurable depth (default: 3).
- Alpha-Beta pruning and capture/promotion move ordering.
- Material and positional heuristic evaluation.
- New Game and Undo Move controls.

## Requirements

- Python 3.10+
- pygame
- python-chess

## Setup (macOS / Apple Silicon)

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python main.py
```

## Controls

- Click a white piece, then click a highlighted destination square.
- `R`: restart the game.
- `U`: undo the most recent turn (player + AI moves where available).
- Pawn promotion defaults to Queen.

## Run tests

From the project root:

```bash
python -m unittest discover -s tests -v
```

## Project structure

```text
chess-ai-minimax/
├── main.py
├── requirements.txt
├── src/
│   ├── config.py
│   ├── evaluation.py
│   ├── minimax.py
│   ├── board_renderer.py
│   └── game.py
└── tests/
    ├── test_evaluation.py
    └── test_minimax.py
```

## Algorithm overview

The evaluation function returns a score from White's perspective. Positive scores favor White; negative scores favor Black. Minimax maximizes the score when White is to move and minimizes it when Black is to move. Alpha-Beta pruning skips branches that cannot affect the final decision.

The default search depth is 3 plies (three half-moves), not three full turns.

## Limitations / future improvements

- The AI searches synchronously on the Pygame thread; deeper searches may temporarily pause the interface.
- The heuristic is intentionally educational, not a grandmaster-level chess evaluation.
- Possible extensions: iterative deepening, transposition tables, quiescence search, opening books, stronger piece-square tables, and a background AI thread.
