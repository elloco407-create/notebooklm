# Plants vs. Zombies: Hybrid Version

This is a prototype of a Plants vs. Zombies game with hybrid plants implemented in Python using Pygame.

## Features

- **Grid-based System**: 9x5 grid for planting.
- **Hybrid Plants**:
  - **PeaSunflower**: Generates sun periodically and shoots peas at zombies in its row.
  - **WallNutBomb**: High health defensive plant that explodes upon death, damaging nearby zombies.
- **Zombies**: Spawn in waves and attack plants.
- **Resource Management**: Collect sun to buy plants.

## Installation

1. Ensure you have Python installed.
2. Install the required dependencies:

```bash
pip install -r requirements.txt
```

## How to Run

From the project root directory (the parent of this folder), run:

```bash
python3 -m pvz_hybrid.main
```

Or from inside this directory:

```bash
python3 main.py
```

## Controls

- **Mouse Click**: Select plants from the top bar.
- **Grid Click**: Place selected plant on the grid if you have enough sun.

## Testing

Run the unit tests to verify game logic:

```bash
python3 -m unittest pvz_hybrid/tests/test_game_logic.py
```
