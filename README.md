# TSP Algorithms Analysis

A comprehensive Python implementation of the Traveling Salesman Problem (TSP) featuring both exact algorithms (brute force, branch-and-bound) and heuristic approaches (Nearest Neighbor, 2-opt, combined). Includes interactive visualization tools, automated benchmarking system, and performance analysis with detailed plots.

## 🎯 Project Overview

This project provides a complete toolkit for understanding and analyzing the Traveling Salesman Problem, one of the most famous NP-hard optimization problems. It demonstrates the trade-offs between optimal solutions and efficient approximations through various algorithms and comprehensive benchmarking.

## 📁 Project Structure

```
project/
├── scripts/              # Python scripts
│   ├── tsp_generator.py      # Generate TSP instances
│   ├── tsp_exact.py          # Exact algorithms (brute force, branch-and-bound)
│   ├── tsp_heuristic.py      # Heuristic algorithms (NN, 2-opt, combined)
│   ├── tsp_visualizer.py     # Visualization tools
│   ├── tsp_benchmark.py      # Benchmarking system
│   ├── demo.py               # Interactive demo script
│   └── test_basic.py          # Basic tests
├── docs/                 # Documentation
│   └── fa/               # Persian documentation
│       ├── source/       # LaTeX and Markdown sources
│       ├── pdfs/         # Generated PDFs
│       └── build/        # Build files (.aux, .log)
├── results/              # Generated results
│   ├── plots/           # Performance plots
│   ├── instances/       # Saved TSP instances
│   └── *.png            # Demo visualizations
├── requirements.txt      # Python dependencies
├── PROJECT_FLOW.md        # Detailed project flow
├── PRESENTATION_SCRIPT.md # Presentation guide
└── README.md             # This file
```

## 🚀 Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Run the Interactive Demo

```bash
python scripts/demo.py
```

This will run through all parts of the presentation:
- Part 1: Introduction & Problem Setup
- Part 2: Exact Algorithm
- Part 3: Heuristic Algorithms
- Part 4: Performance Analysis
- Part 5: Scaling Demonstration

### 3. Run Individual Components

**Generate TSP instances:**
```bash
python scripts/tsp_generator.py
```

**Run benchmarks:**
```bash
python scripts/tsp_benchmark.py
```

**Test heuristics:**
```bash
python scripts/tsp_heuristic.py
```

**Test exact algorithm:**
```bash
python scripts/tsp_exact.py
```

## 📊 What Gets Generated

When you run the demo or benchmarks, the following will be created in `results/`:

- `results/demo_*.png` - Demo visualizations
- `results/plots/` - Performance plots
  - `runtime_comparison.png` - Runtime vs problem size
  - `solution_quality.png` - Solution quality comparison
  - `scaling_analysis.png` - Scaling analysis
- `results/data.csv` - Benchmark data
- `results/instances/` - Saved TSP instances

## 🎬 Presentation Flow

### Part 1: Introduction (2-3 min)
- Explain TSP problem
- Generate instance
- Show cities visualization

### Part 2: Exact Algorithm (2-3 min)
- Run exact algorithm on small instance
- Show optimal solution
- Explain combinatorial explosion

### Part 3: Heuristic Algorithms (4-5 min)
- Nearest Neighbor: Show step-by-step
- 2-opt: Animate improvements
- Combined: Best heuristic
- Compare all solutions

### Part 4: Performance Analysis (3-4 min)
- Show benchmark results
- Display performance plots
- Discuss trade-offs

### Part 5: Scaling (2-3 min)
- Show larger instances
- Demonstrate heuristics still fast
- Visualize solutions

## 🔧 Customization

### Generate Different Instance Types

```python
import sys
sys.path.append('scripts')
from tsp_generator import TSPGenerator

generator = TSPGenerator(seed=42)

# Random cities
instance = generator.generate_random(20, seed=42)

# Clustered cities
instance = generator.generate_clustered(20, n_clusters=3, seed=42)

# Grid-based cities
instance = generator.generate_grid(20, grid_size=5, seed=42)
```

### Run Custom Benchmarks

```python
import sys
sys.path.append('scripts')
from tsp_benchmark import TSPBenchmark

benchmark = TSPBenchmark()
df = benchmark.run_experiment(
    n_values=[5, 10, 15, 20, 25, 30],
    n_trials=5,
    exact_max_n=10
)
benchmark.generate_all_plots(df)
```

## 📈 Algorithms Implemented

### Exact Algorithms
- **Brute Force**: Try all permutations (n ≤ 10)
- **Branch and Bound**: Optimized exact solver with pruning

### Heuristic Algorithms
- **Nearest Neighbor**: Greedy approach
- **2-opt**: Local search improvement
- **NN + 2-opt**: Combined approach (best heuristic)

## 🎯 Tips for Presentation

1. **Start Small**: Begin with 8-10 cities to show exact works
2. **Show the Wow**: Highlight 2-opt improving the route
3. **Use Plots**: Visual performance comparisons are impressive
4. **Explain Trade-offs**: Exact vs heuristic clearly
5. **Scale Up**: Show heuristics work for large instances

## 📝 Notes

- Exact algorithm is slow for n > 10 (combinatorial explosion)
- Heuristics are fast but may not find optimal solution
- 2-opt improvement is visually impressive
- Combined heuristic (NN + 2-opt) is usually best

## 🐛 Troubleshooting

**Import errors**: Make sure all dependencies are installed
```bash
pip install -r requirements.txt
```

**Slow exact algorithm**: This is expected! Use smaller instances (n ≤ 10) for exact.

**Plots not showing**: Check that matplotlib backend is set correctly.

## 📚 References

- TSP is a classic NP-hard problem
- Nearest Neighbor is a simple greedy heuristic
- 2-opt is a local search improvement technique
- Branch-and-bound is a common exact approach

