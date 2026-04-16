## Prerequisites
- Python 3.10+

## Usage

### Play a 2-Player Game using a 6x7 board
```bash
python main.py
```

### Custom Board Sizes
```bash
python main.py --rows <rows> --cols <cols>
```

### Evaluate a Static Board State from JSON
```bash
python main.py --solve_board_json_path path/to/board.json
```

**Example JSON structure (`board.json`)**:
```json
{
  "board": [
    ["*", "*", "*", "*", "*", "*", "*"],
    ["*", "*", "*", "*", "*", "*", "*"],
    ["*", "*", "*", "*", "*", "*", "*"],
    ["*", "*", "*", "*", "*", "*", "*"],
    ["*", "o", "o", "o", "*", "*", "*"],
    ["*", "x", "x", "x", "x", "*", "*"]
  ]
}
```

## Architecture Layout
- `board.py`: Board is stored here and logic for dropping pieces and checking wins is handled here.
- `player.py`: Player state is stored here.
- `main.py`: Handles all formatting, user I/O, and `argparse` configuration.
