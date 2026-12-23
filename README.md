# Minesweeper AI

A Python implementation of Minesweeper with an AI that analyzes the revealed board and chooses safe moves.

## Features

- Traditional Minesweeper board generation
- AI-assisted move selection
- CLI-based gameplay
- Automated game simulation

## Requirements

- Python 3

## Getting Started

From the project directory, run:

```bash
python main.py
```

## How It Works

The AI examines revealed cells and their neighboring mine counts, identifies confirmed safe or mined cells, and selects an action based on that analysis. If there is no immediately certain move, it uses a probability-based strategy.

## Project Structure

- `main.py` — application entry point and game loop

## License

No license specified.
