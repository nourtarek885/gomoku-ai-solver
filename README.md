# Gomoku AI Solver

A Python implementation of **Gomoku (Five in a Row)** featuring two game modes: Human vs AI and AI vs AI. The project explores adversarial search algorithms and heuristic evaluation to create AI players capable of making strategic moves.

## Features

- **Human vs AI:** Play Gomoku against an AI opponent using the Minimax algorithm.
- **AI vs AI:** Watch two AI players compete, using Minimax and Alpha-Beta Pruning.
- **Heuristic Evaluation:** Evaluate board positions to help the AI select promising moves.
- **Graphical Interface:** Play on a 19×19 board using a Tkinter-based GUI.

## Algorithms

The project implements the following AI techniques:

- **Minimax:** A decision-making algorithm that explores possible moves and selects the move that maximizes the AI's outcome while considering the opponent's best responses.
- **Alpha-Beta Pruning:** An optimization of Minimax that reduces the number of game states explored by pruning branches that cannot affect the final decision.
- **Heuristic Evaluation:** Assigns scores to board positions to estimate their strategic value.

## Technologies Used

- Python
- Tkinter
- Pillow (PIL)
- Minimax
- Alpha-Beta Pruning

## Project Structure

```text
gomoku-ai-solver/
│
├── game_logic.py
├── human_vs_ai_exe.py
├── ai_vs_ai_exe.py
├── wooden.jpeg
├── requirements.txt
└── README.md
```

## Getting Started

### Prerequisites

- Python installed on your machine.
- Tkinter available in your Python installation.

### Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/nourtarek885/gomoku-ai-solver.git
   ```

2. Navigate to the project directory:

   ```bash
   cd gomoku-ai-solver
   ```

3. Install the required dependencies:

   ```bash
   pip install -r requirements.txt
   ```

### Running the Project

**Human vs AI**

```bash
python3 human_vs_ai_exe.py
```

**AI vs AI**

```bash
python3 ai_vs_ai_exe.py
```

## Learning Objectives

This project provided practical experience with:

- Implementing adversarial search algorithms.
- Understanding Minimax and Alpha-Beta Pruning.
- Designing heuristic evaluation functions.
- Applying artificial intelligence concepts to a board game.
- Developing a graphical application using Python and Tkinter.

---
## Contributors

This project was collaboratively developed by:

- **Nour T. Seif**
- **Basmala Mohamed**

**Developed as part of the Artificial Intelligence course at the Faculty of Computers and Artificial Intelligence, Cairo University.**
