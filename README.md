# 💣 Minesweeper AI

*A classic game of logic, probability, and occasionally terrible decisions.*

## 📖 About the Project

Minesweeper AI is a personal Python project aimed at recreating the classic Minesweeper game and eventually developing an AI capable of solving it.

The project begins with implementing the fundamental game mechanics before progressing towards logical inference, constraint-based reasoning, and probability-driven decision-making.

As my first independent Python project, it also serves as an opportunity to strengthen my programming, problem-solving, and software engineering skills.

## 🚧 Development Status

**Status: Early Development**

### ✅ Completed Features

- [x] Generate Minesweeper boards with custom dimensions
- [x] Randomly distribute mines across the board
- [x] Prevent duplicate mine placement
- [x] Validate mine counts
- [x] Identify neighbouring cells, including edges and corners
- [x] Calculate the number of adjacent mines
- [x] Implement basic automated tests

### 🔨 Currently Working On

- [ ] Populate the board with neighbouring mine counts

## 🗺️ Development Roadmap

### Phase 1: Core Game Mechanics

- [ ] Populate the board with adjacent mine counts
- [ ] Implement cell revealing
- [ ] Automatically reveal connected empty cells
- [ ] Allow players to flag suspected mines
- [ ] Implement win and loss conditions
- [ ] Ensure the first move is safe
- [ ] Create a playable command-line version

### Phase 2: Graphical Interface

- [ ] Create a graphical interface using Tkinter
- [ ] Display an interactive Minesweeper grid
- [ ] Implement mouse controls for revealing and flagging
- [ ] Add a mine counter
- [ ] Add restart functionality
- [ ] Introduce difficulty settings

### Phase 3: Basic AI Solver

- [ ] Allow the AI to analyse the revealed board
- [ ] Identify guaranteed safe cells
- [ ] Identify confirmed mine locations
- [ ] Implement logical deduction rules
- [ ] Allow the AI to make automatic moves

### Phase 4: Advanced AI

- [ ] Implement constraint-based reasoning
- [ ] Analyse overlapping numerical constraints
- [ ] Calculate mine probabilities
- [ ] Select moves based on estimated risk
- [ ] Enable fully automated gameplay

### Phase 5: Testing & Optimisation

- [ ] Expand automated test coverage
- [ ] Test different board dimensions and difficulties
- [ ] Measure AI win rates
- [ ] Compare different solving strategies
- [ ] Optimise algorithm performance

## 🛠️ Technologies

| Category | Technology |
|----------|------------|
| Programming Language | Python |
| Standard Libraries | random |
| Planned GUI | Tkinter |
| Development Environment | Visual Studio Code |
| Version Control | Git & GitHub |

No external Python dependencies are currently required.

## 🚀 Getting Started

### Requirements

- Python 3

### Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/KJENeural/minesweeper_ai.git
   ```

2. Navigate into the project directory:

   ```bash
   cd minesweeper_ai
   ```

3. Run the automated tests:

   ```bash
   python test.py
   ```

**Note:** The project is still under development. Interactive gameplay has not yet been implemented.

## 🧠 How It Works

### Current Implementation

The Minesweeper board is represented using a two-dimensional Python list.

Each cell contains one of the following values:

| Value | Meaning |
|-------|---------|
| `-1` | Mine |
| `0` | Empty cell with no adjacent mines |
| `1–8` | Number of adjacent mines (after board population) |

The current implementation includes functions for:

- Generating boards of different dimensions
- Randomly placing mines
- Identifying valid neighbouring coordinates
- Counting mines in neighbouring cells

### Planned AI Implementation

The AI will eventually analyse the visible game state without accessing hidden mine locations.

It will use logical deductions to identify safe cells and confirmed mines.

When logical deductions are insufficient, the AI will attempt to estimate mine probabilities and select moves that minimise risk.

The long-term goal is to compare different solving approaches and evaluate their performance.

## 📁 Project Structure

```text
minesweeper_ai/
├── main.py       # Core Minesweeper functions
├── test.py       # Automated tests
├── README.md     # Project documentation
└── .gitignore    # Files excluded from version control
```

The project structure will evolve as additional features are implemented.

## 🎯 Learning Objectives

Through this project, I aim to develop a deeper understanding of:

- Python programming and data structures
- Algorithm design and optimisation
- Modular software development
- Automated testing and debugging
- Git version control
- Logical inference and constraint satisfaction
- Probability-based decision-making

## 📜 License

No license has been specified for this project.

---

*Currently teaching Python how to play Minesweeper. The intelligence part comes later.*