# Presentation Script - TSP Project
**Duration: 15-20 minutes**

---

## 🎬 Part 1: Introduction & Problem Setup (2-3 min)

### What to do:
1. **Open PDF:** `docs/fa/pdfs/tsp_generator_fa.pdf`
2. **Read and explain** the PDF to your master:
   - "This file generates TSP problem instances"
   - "It creates cities on a plane and calculates distances"
   - "We have three types: random, clustered, and grid"
   - "This is the input for all our algorithms"
3. **Open code:** `scripts/tsp_generator.py` - Show the main functions:
   - **`generate_random(n, ...)`**: Creates n cities with random coordinates using `numpy.random.uniform`. Returns a dictionary with cities and distance matrix.
   - **`_calculate_distance_matrix(cities)`**: Calculates Euclidean distance between all city pairs using the formula: √[(x₁-x₂)² + (y₁-y₂)²]. Returns an n×n matrix.
   - **`save_instance()` / `load_instance()`**: Saves/loads instances as JSON files for reproducibility.
4. **Run:** `python scripts/demo.py`
5. **Wait for Part 1** - It will generate `results/demo_cities.png`
6. **Open the image** - Show `results/demo_cities.png` in your file viewer

### What to say:
- "This is the Traveling Salesman Problem (TSP)"
- "We have cities on a plane, need to visit each exactly once, return to start, minimize distance"
- "This is a classic NP-hard problem with real-world applications"
- "Today I'll show you exact and heuristic solutions"

### Show:
- The PDF (`docs/fa/pdfs/tsp_generator_fa.pdf`)
- The code (`scripts/tsp_generator.py`)
- The cities plot (`results/demo_cities.png`)
- Point out: "10 cities, random distribution"

### 📌 Important Notes (for you, not to read to master):
- **Three input types**: We created random, clustered, and grid structures to simulate real-world scenarios
- **All algorithms tested**: Both exact and heuristic algorithms are tested on the same structures
- **Random seed**: Each demo run uses a different random seed, so you'll see different maps each time

**Press Enter to continue...**

---

## 🔍 Part 2: Exact Algorithm (2-3 min)

### What to do:
1. **Open PDF:** `docs/fa/pdfs/tsp_exact_fa.pdf`
2. **Read and explain** the PDF to your master:
   - "This file contains exact algorithms that find the optimal solution"
   - "We have brute force and branch-and-bound"
   - "Brute force tries all possible routes"
   - "This is very slow for large instances"
3. **Open code:** `scripts/tsp_exact.py` - Show the brute force function (lines 26-55):
   - **`brute_force()`**: Uses `itertools.permutations` to try all possible routes. For each permutation, calculates total distance using `_calculate_tour_distance()`. Keeps track of the best tour and distance. Time complexity: O(n!)
   - **`_calculate_tour_distance(tour)`**: Sums up distances between consecutive cities in the tour from the distance matrix.
4. **Continue demo** - Press Enter (demo continues automatically)
5. **Watch terminal** - It runs exact algorithm on 8 cities
6. **Open:** `results/demo_exact.png` when generated

### What to say:
- "Exact algorithms find the OPTIMAL solution"
- "We use brute force - try all possible routes"
- "For 8 cities: 7!/2 = 2,520 possible routes"
- "This is combinatorial explosion - grows factorially"
- "That's why we only use it for small instances"

### Show:
- The PDF (`docs/fa/pdfs/tsp_exact_fa.pdf`)
- Code: `tsp_exact.py` - highlight the brute force logic
- The exact solution plot (`results/demo_exact.png`)
- Point out: "This is guaranteed optimal, but slow"

### 📌 Important Notes (for you, not to read to master):
- **Purpose**: Exact algorithms are used to find optimal solutions for small instances (up to 10 cities)
- **Comparison baseline**: We use exact solutions to compare the quality of heuristic solutions
- **Shows limitations**: Demonstrates why we need heuristic methods for larger instances

**Press Enter to continue...**

---

## ⚡ Part 3: Heuristic Algorithms (4-5 min) ⭐ **MOST IMPORTANT**

### What to do:
1. **Open PDF:** `docs/fa/pdfs/tsp_heuristic_fa.pdf`
2. **Read and explain** the PDF to your master:
   - "This file contains heuristic algorithms - fast but not necessarily optimal"
   - "We have Nearest Neighbor, 2-opt, and combined method"
   - "Nearest Neighbor always goes to the closest city"
   - "2-opt improves the route by swapping edges"
   - "The combination gives the best results"
3. **Open code:** `scripts/tsp_heuristic.py` - Show:
   - **`nearest_neighbor(start_city=0)`**: Greedy algorithm. Starts from a city, maintains a set of unvisited cities. In each iteration, finds the nearest unvisited city using `min()` with distance matrix. Adds to tour and continues. Time complexity: O(n²)
   - **`two_opt(initial_tour, ...)`**: Local search improvement. Tries all pairs of edges (i, j). If swapping edges reduces total distance, reverses the segment between i+1 and j. Repeats until no improvement. Returns improvement history if verbose=True.
   - **`nearest_neighbor_plus_2opt()`**: Combines both methods - first runs NN to get initial solution, then improves it with 2-opt.
4. **Continue demo** - Press Enter
5. **Watch terminal** - Shows NN, 2-opt, and combined results
6. **Open images in order:**
   - `results/demo_nn.png` (Nearest Neighbor)
   - `results/demo_2opt.png` (Improved with 2-opt)
   - `results/demo_combined.png` (Best heuristic)
   - `results/demo_comparison.png` (Side-by-side)

### What to say:

**3a. Nearest Neighbor:**
- "Heuristics are FAST but may not be optimal"
- "Nearest Neighbor: always go to closest unvisited city"
- "Very simple, very fast - O(n²) time"
- Show: `results/demo_nn.png` - "This is the initial solution"

**3b. 2-opt Improvement:** ⭐ **WOW MOMENT**
- "2-opt improves the route by swapping edges"
- "Watch how it reduces the distance!"
- Show: `results/demo_2opt.png` - "See the improvement?"
- Point out distance reduction in terminal output
- "This is local search - iteratively improves"

**3c. Combined:**
- "Best approach: NN first, then 2-opt improvement"
- Show: `results/demo_comparison.png` - "Compare all three"
- "Combined gives best balance of speed and quality"

### Show:
- The PDF (`docs/fa/pdfs/tsp_heuristic_fa.pdf`)
- Code: `tsp_heuristic.py` - explain the algorithms
- All comparison images
- Terminal output showing distances and times

### 📌 Important Notes (for you, not to read to master):
- **Purpose**: Heuristic algorithms solve large instances that exact algorithms cannot handle
- **Trade-off**: Shows the balance between speed and solution quality
- **Demonstration**: Shows how we can dramatically increase speed with minimal quality reduction

**Press Enter to continue...**

---

## 📊 Part 4: Performance Analysis (3-4 min)

### What to do:
1. **Open PDF:** `docs/fa/pdfs/tsp_benchmark_fa.pdf`
2. **Read and explain** the PDF to your master:
   - "This file runs systematic benchmarks"
   - "It tests different sizes from 5 to 30 cities"
   - "It compares exact and heuristic algorithms"
   - "It generates plots showing runtime and quality"
3. **Open code:** `scripts/tsp_benchmark.py` - Show the main functions:
   - **`run_experiment(n_values, n_trials, ...)`**: For each n, generates multiple random instances. Runs all algorithms (exact for small n, heuristics for all). Collects runtime and distance data. Returns a pandas DataFrame.
   - **`plot_runtime_comparison(df)`**: Groups data by n, calculates mean runtime for each algorithm. Plots with logarithmic y-axis to show exponential vs linear growth.
   - **`plot_solution_quality(df)`**: For instances with exact solutions, calculates quality ratios (heuristic_distance / exact_distance). Shows how close heuristics are to optimal.
   - **`generate_all_plots(df)`**: Calls all plotting functions and saves to `results/plots/`.
4. **Continue demo** - Press Enter (this takes a minute - runs benchmarks)
5. **Wait for completion** - Terminal shows progress
6. **Open plots:**
   - `results/plots/runtime_comparison.png`
   - `results/plots/solution_quality.png`
   - `results/plots/scaling_analysis.png`
7. **Open:** `results/data.csv` - Show a few rows

### What to say:
- "Let's systematically compare performance"
- "We tested sizes from 5 to 30 cities"
- "Multiple trials for each size"

**Show Runtime Plot:**
- "Exact algorithm: exponential growth - becomes impractical"
- "Heuristics: nearly linear - stay fast even for 30 cities"
- Point out: "See the huge difference at n=20, 30"

**Show Quality Plot:**
- "Heuristics are close to optimal - usually within 5-10%"
- "Combined (NN+2-opt) is best - often within 2-3% of optimal"
- "This is the trade-off: speed vs optimality"

**Show Scaling Plot:**
- "As problem size grows, exact becomes impossible"
- "Heuristics scale well - practical for real applications"

### Show:
- The PDF (`docs/fa/pdfs/tsp_benchmark_fa.pdf`)
- Code: `tsp_benchmark.py`
- All three plots
- Maybe a few rows from `data.csv` to show the numbers

### 📌 Important Notes (for you, not to read to master):
- **Systematic comparison**: We systematically compare different algorithms on the same structures
- **Plot generation**: Generates plots for the presentation
- **Performance analysis**: Shows which algorithm performs better under different conditions
- **Limitation demonstration**: Shows why we need heuristic algorithms for large sizes

**Press Enter to continue...**

---

## 📈 Part 5: Scaling Demonstration (2-3 min)

### What to do:
1. **Open PDF:** `docs/fa/pdfs/tsp_visualizer_fa.pdf` (optional, if time permits)
2. **Continue demo** - Press Enter
3. **Watch terminal** - Shows solutions for 15, 20, 30 cities
4. **Open images:**
   - `results/demo_scaling_15.png`
   - `results/demo_scaling_20.png`
   - `results/demo_scaling_30.png`

### What to say:
- "For larger instances, exact algorithm is impossible"
- "30 cities: would take years with exact algorithm"
- "But heuristics solve it in milliseconds!"
- "This is why heuristics are essential for real-world TSP"

### Show:
- The scaling images
- Terminal output showing fast execution times
- "Notice how the route still looks good even for 30 cities"

### 📌 Important Notes (for you, not to read to master):
- **Visualization purpose**: This file doesn't optimize solutions, but makes them visible and understandable
- **Visual comparison**: We can see the structure of cities, compare different algorithm paths, and show 2-opt improvement visually
- **Presentation impact**: This section increases the visual impact of the project and is very important for video presentation

---

## 🎯 Conclusion (1-2 min)

### What to do:
1. **Open PDF:** `docs/fa/pdfs/demo_fa.pdf` (optional summary)
2. **Show final summary** from terminal

### What to say:
- "We implemented both exact and heuristic algorithms"
- "Exact: optimal but slow - only for small instances"
- "Heuristics: fast and near-optimal - practical for real problems"
- "2-opt improvement is the key - makes solutions much better"
- "The combination (NN + 2-opt) gives best results"

### Show:
- Final summary from terminal
- Maybe one more comparison plot
- "Thank you for your attention. Questions?"

### 📌 Important Notes (for you, not to read to master):
- **Demo script**: This is the main script that shows the entire project flow step by step
- **Reproducibility**: Each run uses a random seed (displayed at start), so results are consistent within one run but different between runs
- **Ready outputs**: All images and plots are ready for use in the presentation
- **Organized**: Each section runs separately, so you can pause between them

---

## 📝 Quick Reference

**Files to have open:**
- Terminal (running demo)
- File viewer (for images)
- Code editor (for showing code)
- PDF viewer (for Persian docs)

**Key PDFs to show:**
- `docs/fa/pdfs/tsp_generator_fa.pdf` - Part 1
- `docs/fa/pdfs/tsp_exact_fa.pdf` - Part 2
- `docs/fa/pdfs/tsp_heuristic_fa.pdf` - Part 3 (most important)
- `docs/fa/pdfs/tsp_benchmark_fa.pdf` - Part 4
- `docs/fa/pdfs/tsp_visualizer_fa.pdf` - Part 5 (optional)
- `docs/fa/pdfs/demo_fa.pdf` - Conclusion (optional)

**Key images to show:**
- `results/demo_cities.png` - Problem setup
- `results/demo_exact.png` - Optimal solution
- `results/demo_comparison.png` - All heuristics
- `results/plots/runtime_comparison.png` - Performance
- `results/plots/solution_quality.png` - Quality comparison

**Key code files:**
- `scripts/tsp_generator.py` - Input generation
- `scripts/tsp_exact.py` - Exact algorithms
- `scripts/tsp_heuristic.py` - Heuristic algorithms
- `scripts/tsp_benchmark.py` - Benchmarking
- `scripts/demo.py` - Main demo script

**Timing tips:**
- Don't rush Part 3 (heuristics) - this is the most impressive
- Part 4 (benchmarks) takes time to run - use this time to explain what's happening
- Read PDFs clearly and explain them before showing code
- Keep eye contact, not just reading from screen
- Pause after each part for questions if needed

---

## 📋 Presentation Flow Summary

For each part:
1. **Open PDF** → Read and explain to master
2. **Open code** → Show relevant functions
3. **Run code** → Execute demo/algorithm
4. **Show results** → Display images/plots/outputs
5. **Explain** → Connect PDF explanation to actual results

---

**Good luck with your presentation! 🚀**
