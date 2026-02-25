# 8-Puzzle Solver: BFS vs A*

> Comparative analysis of uninformed (BFS) and informed (A*) search algorithms on the classic 8-puzzle problem

[![Python](https://img.shields.io/badge/Python-3.6+-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

## 📊 Key Results

A* with Manhattan distance heuristic achieves **82.9% average efficiency improvement** over BFS:
- **Easy puzzles:** 76-83% fewer nodes explored
- **Hard puzzles:** **95.7% reduction** (276 nodes → 12 nodes)
- Consistent optimal solutions guaranteed

---

## 🎯 What is This?

The 8-puzzle is a classic AI problem featuring a 3×3 grid with 8 numbered tiles and one empty space. This project implements and compares two fundamental search strategies:

1. **Breadth-First Search (BFS)** - Uninformed search exploring all possibilities
2. **A\* Search** - Informed search using Manhattan distance heuristic

**Goal:** Demonstrate how domain knowledge (heuristics) dramatically improves search efficiency.

---

## 🚀 Quick Start

### Prerequisites
```bash
Python 3.6+
matplotlib (optional, for visualizations)
```

### Installation
```bash
# Clone repository
git clone https://github.com/yourusername/8-Puzzle-Solver-BFS-vs-AStar.git
cd 8-Puzzle-Solver-BFS-vs-AStar

# Install dependencies (optional)
pip install matplotlib
```

### Run
```bash
python main.py
```

**Output:**
```
======================================================================
8-PUZZLE SOLVER: BFS vs A*
======================================================================

Test: Easy (2 moves)
BFS: 13 nodes | A*: 3 nodes | Improvement: 76.9%

Test: Very Hard (18 moves)
BFS: 276 nodes | A*: 12 nodes | Improvement: 95.7%

Average A* Improvement: 82.9%

📊 Creating visualizations...
✓ Saved: graph1_nodes_comparison.png
✓ Saved: graph2_efficiency.png
```

---

## 📂 Project Structure

```
8-Puzzle-Solver-BFS-vs-AStar/
├── algorithms.py              # BFS and A* implementations
├── main.py                    # Test runner and visualization
├── graph1_nodes_comparison.png
├── graph2_efficiency.png
├── REPORT.txt                 # Detailed analysis
└── README.md
```

---

## 🧠 How It Works

### The Problem
```
Start:          Goal:
1 2 3          1 2 3
4 _ 5    →     4 5 6
7 8 6          7 8 _
```

Slide tiles into the empty space to reach the goal configuration.

### Breadth-First Search (BFS)
- **Strategy:** Explore all states level by level
- **Advantage:** Guaranteed shortest path
- **Disadvantage:** Explores many useless states
- **Complexity:** O(b^d) where b ≈ 2.5, d = solution depth

### A\* Search
- **Strategy:** Use f(n) = g(n) + h(n)
  - g(n) = actual cost from start
  - h(n) = Manhattan distance heuristic
- **Advantage:** Guides search toward goal
- **Guarantee:** Optimal (Manhattan distance is admissible)
- **Complexity:** Much better in practice

### Manhattan Distance Heuristic
For each tile, sum of horizontal and vertical distances to goal position.

**Example:**
```
Current:        Goal:
1 2 3          1 2 3
4 _ 5    →     4 5 6
7 8 6          7 8 _

Tile 5: at (1,2), should be at (1,1) → distance = 1
Tile 6: at (2,2), should be at (1,2) → distance = 1
Tile 8: at (2,1), should be at (2,0) → distance = 1
Total heuristic = 3
```

**Why it works:** Never overestimates true cost (admissible) → guarantees optimal solution.

---

## 📈 Performance Analysis

### Test Results

| Test Case | Optimal Path | BFS Nodes | A* Nodes | Improvement |
|-----------|--------------|-----------|----------|-------------|
| Easy (2 moves) | 2 | 13 | 3 | 76.9% |
| Medium (5 moves) | 5 | 17 | 4 | 76.5% |
| Medium (8 moves) | 8 | 29 | 5 | 82.8% |
| Hard (12 moves) | 12 | 29 | 5 | 82.8% |
| **Very Hard (18 moves)** | 18 | **276** | **12** | **95.7%** |

**Average Improvement: 82.9%**

### Key Findings

1. **Both algorithms find optimal solutions** (shortest paths)
2. **A\* explores dramatically fewer nodes** - especially on hard problems
3. **Heuristic quality matters** - Manhattan distance provides excellent guidance
4. **Efficiency gap widens with difficulty** - From 77% to 96% improvement

### Visualizations

**Graph 1: Nodes Expanded Comparison**

![Nodes Comparison](graph1_nodes_comparison.png)

Shows BFS (red) vs A* (green) nodes explored. Note the dramatic difference on the Very Hard case.

**Graph 2: Efficiency Gains**

![Efficiency](graph2_efficiency.png)

Percentage reduction in nodes explored by A*. All test cases exceed 75% improvement.

---

## 🔧 Usage

### Basic Usage
```python
from algorithms import bfs, astar

# Define puzzle
start = [[1, 2, 3], [4, 0, 5], [7, 8, 6]]
goal = [[1, 2, 3], [4, 5, 6], [7, 8, 0]]

# Run BFS
bfs_result = bfs(start, goal)
print(f"BFS explored {bfs_result['nodes_expanded']} nodes")

# Run A*
astar_result = astar(start, goal)
print(f"A* explored {astar_result['nodes_expanded']} nodes")
```

### Custom Test Cases

Edit `main.py` to test your own puzzles:

```python
# In get_test_boards()
board1 = [
    [2, 3, 1],
    [5, 0, 4],
    [6, 7, 8]
]
```

Rules:
- Use `0` for empty space
- Use numbers `1-8` for tiles
- Each number must appear exactly once

---

## 📊 Implementation Details

### Algorithms

**BFS (`algorithms.py`):**
- FIFO queue for frontier
- Set for explored states
- Parent pointers for path reconstruction
- Guarantees optimal solution

**A\* (`algorithms.py`):**
- Priority queue ordered by f-value
- Manhattan distance heuristic
- Admissible → guarantees optimality
- Consistent → optimal efficiency

### Data Structures
- **Board representation:** 3×3 list
- **State storage:** Tuples for hashing
- **Queue:** Python `deque` (BFS) and `heapq` (A*)
- **Explored set:** Python `set` for O(1) lookup

### Optimizations
- Duplicate state detection
- Efficient heuristic computation
- Minimal memory allocation
- Early goal detection

---

## 📚 Educational Value

This project demonstrates:

✅ **Search Algorithms** - BFS, A*, informed vs uninformed
✅ **Heuristic Design** - Admissibility, consistency, domain knowledge
✅ **Algorithm Analysis** - Time/space complexity, empirical testing
✅ **Graph Search** - State space representation, path finding
✅ **Python Skills** - Clean code structure, data structures, visualization

Perfect for:
- AI/CS students learning search algorithms
- Understanding the power of heuristics
- Algorithm performance analysis
- Portfolio projects

---

## 🎓 Detailed Report

See [REPORT.txt](REPORT.txt) for:
- Complete algorithm explanations
- Mathematical analysis
- Detailed experimental methodology
- Discussion of results and heuristics
- Future improvements

---

## 🛠️ Technologies Used

- **Language:** Python 3.6+
- **Visualization:** matplotlib
- **Data Structures:** deque, heapq, set, dict
- **Testing:** 5 predefined test cases with varying difficulty

---

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🤝 Contributing

Contributions welcome! Ideas:
- Additional heuristics (pattern databases, linear conflict)
- GUI for interactive solving
- Larger puzzles (15-puzzle, 24-puzzle)
- Alternative algorithms (IDA*, bidirectional search)

---

## 👤 Author

**Asif Khan**
- Student: B.Sc. Artificial Intelligence, TH Deggendorf
- Project: AI Course - Search Algorithms

---

## 📖 References

- Russell, S., & Norvig, P. (2020). *Artificial Intelligence: A Modern Approach* (4th ed.)
- Hart, P. E., Nilsson, N. J., & Raphael, B. (1968). A Formal Basis for the Heuristic Determination of Minimum Cost Paths. *IEEE Transactions on Systems Science and Cybernetics*

---

## ⭐ Acknowledgments

- Inspired by classic AI search problems
- Built as coursework for Artificial Intelligence fundamentals
- Demonstrates practical application of theoretical concepts

---

**Found this helpful? Give it a ⭐!**