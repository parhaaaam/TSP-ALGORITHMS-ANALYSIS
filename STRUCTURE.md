# Project Structure

## 📁 Directory Organization

```
project/
├── scripts/                 # All Python code
│   ├── __init__.py
│   ├── demo.py              # Main demo script
│   ├── test_basic.py        # Basic tests
│   ├── tsp_generator.py     # Input generator
│   ├── tsp_exact.py         # Exact algorithms
│   ├── tsp_heuristic.py     # Heuristic algorithms
│   ├── tsp_visualizer.py    # Visualization
│   └── tsp_benchmark.py     # Benchmarking
│
├── docs/                     # Documentation
│   └── fa/                   # Persian documentation
│       ├── source/           # Source files (.tex, .md)
│       ├── pdfs/             # Generated PDFs
│       └── build/            # Build artifacts (.aux, .log)
│
├── results/                  # Generated outputs
│   ├── plots/               # Performance plots
│   ├── instances/           # Saved TSP instances
│   └── *.png                # Demo images
│
├── venv/                     # Python virtual environment
│
├── README.md                 # Project overview
├── PROJECT_FLOW.md          # Implementation details
├── PRESENTATION_GUIDE.md    # Presentation tips
├── PRESENTATION_SCRIPT.md   # Step-by-step script
├── STRUCTURE.md             # This file
├── requirements.txt         # Dependencies
└── Project1 Description.pdf # Original assignment
```

## 🚀 Running Scripts

**Important:** Always run scripts from the **project root directory**.

```bash
# From project root:
python scripts/demo.py
python scripts/tsp_benchmark.py
python scripts/test_basic.py
```

The scripts will automatically:
- Import from each other (they're in the same `scripts/` directory)
- Create outputs in `results/` (relative to project root)
- Work correctly with all paths

## 📄 Documentation Files

- **README.md** - Project overview and quick start
- **PROJECT_FLOW.md** - Detailed implementation plan
- **PRESENTATION_GUIDE.md** - Tips for presenting
- **PRESENTATION_SCRIPT.md** - Step-by-step presentation guide
- **STRUCTURE.md** - This file (directory organization)

## 📚 Persian Documentation

All Persian PDFs are in `docs/fa/pdfs/`:
- `tsp_generator_fa.pdf`
- `tsp_exact_fa.pdf`
- `tsp_heuristic_fa.pdf`
- `tsp_benchmark_fa.pdf`
- `demo_fa.pdf`
- `tsp_visualizer_fa.pdf`

Source files (`.tex`, `.md`) are in `docs/fa/source/` for editing.

## 🎯 Quick Commands

```bash
# Run demo
python scripts/demo.py

# Run tests
python scripts/test_basic.py

# Run benchmarks
python scripts/tsp_benchmark.py

# Clean results (if needed)
rm -rf results/*
```


