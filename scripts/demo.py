"""
Interactive Demo Script for TSP Presentation
This is the main script to run during your presentation.
"""

import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import time
import os
import random
import math

from tsp_generator import TSPGenerator
from tsp_exact import TSPExact
from tsp_heuristic import TSPHeuristic
from tsp_visualizer import TSPVisualizer


def factorial(n):
    """Calculate factorial."""
    if n <= 1:
        return 1
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def print_section(title):
    """Print a formatted section header."""
    print("\n" + "="*70)
    print(f"  {title}")
    print("="*70 + "\n")


def demo_part1_introduction(random_seed=None):
    """Part 1: Introduction and Problem Setup"""
    print_section("PART 1: Introduction & Problem Setup")
    
    print("The Traveling Salesman Problem (TSP):")
    print("  - Visit all cities exactly once")
    print("  - Return to starting city")
    print("  - Minimize total distance")
    print()
    
    # Generate instance with random seed
    # Using 8 cities so we can use the same instance for exact algorithm
    if random_seed is None:
        random_seed = random.randint(1, 1000000)
    
    print(f"Generating a TSP instance with 8 cities (seed: {random_seed})...")
    print("(Using 8 cities so we can demonstrate exact algorithm on the same instance)")
    generator = TSPGenerator(seed=random_seed)
    instance = generator.generate_random(8, seed=random_seed)
    
    print(f"Instance generated: {instance['n']} cities")
    print(f"City coordinates range: X=[0, 100], Y=[0, 100]")
    print()
    
    # Visualize cities
    print("Visualizing cities...")
    visualizer = TSPVisualizer(instance['cities'], instance['distance_matrix'])
    
    fig, ax = plt.subplots(figsize=(10, 8))
    visualizer.plot_cities(ax=ax, title="TSP Instance: 8 Cities")
    plt.tight_layout()
    plt.savefig('results/demo_cities.png', dpi=150, bbox_inches='tight')
    print("Cities plot saved to results/demo_cities.png")
    plt.close()
    
    return instance, visualizer, random_seed


def demo_part2_exact_algorithm(instance, visualizer, random_seed):
    """Part 2: Exact Algorithm"""
    print_section("PART 2: Exact Algorithm")
    
    print("Exact algorithms find the OPTIMAL solution.")
    print("We'll use brute force for small instances (tries all possible routes).")
    print()
    print(f"Using the SAME instance from Part 1 ({instance['n']} cities)...")
    print("This ensures consistency - we're solving the exact same problem!")
    print()
    
    print("Running exact algorithm (brute force)...")
    print("This may take a moment...")
    
    exact_solver = TSPExact(instance['cities'], instance['distance_matrix'])
    tour_exact, dist_exact, time_exact = exact_solver.brute_force()
    
    print(f"\n✓ Exact solution found!")
    print(f"  Optimal tour: {tour_exact}")
    print(f"  Optimal distance: {dist_exact:.2f}")
    print(f"  Runtime: {time_exact:.4f} seconds")
    print()
    print("Note: For n cities, there are (n-1)!/2 possible routes.")
    n = instance['n']
    num_routes = factorial(n - 1) // 2
    print(f"      For {n} cities: {num_routes} possible routes!")
    print()
    
    # Visualize using the same visualizer
    fig, ax = plt.subplots(figsize=(10, 8))
    visualizer.plot_tour(tour_exact, ax=ax, title="Exact Solution (Optimal)", color='green')
    plt.tight_layout()
    plt.savefig('results/demo_exact.png', dpi=150, bbox_inches='tight')
    print("Exact solution plot saved to results/demo_exact.png")
    plt.close()
    
    return instance, visualizer, tour_exact, dist_exact


def demo_part3_heuristics(instance, visualizer):
    """Part 3: Heuristic Algorithms"""
    print_section("PART 3: Heuristic Algorithms")
    
    print("Heuristics find GOOD solutions FAST (but not necessarily optimal).")
    print()
    
    heuristic_solver = TSPHeuristic(instance['cities'], instance['distance_matrix'])
    
    # Nearest Neighbor
    print("1. Nearest Neighbor Heuristic:")
    print("   Strategy: Always go to the nearest unvisited city")
    print("   Running...")
    
    tour_nn, dist_nn, time_nn = heuristic_solver.nearest_neighbor()
    
    print(f"   ✓ Solution found!")
    print(f"     Tour: {tour_nn}")
    print(f"     Distance: {dist_nn:.2f}")
    print(f"     Runtime: {time_nn*1000:.4f} milliseconds")
    print()
    
    # Visualize NN
    fig, ax = plt.subplots(figsize=(10, 8))
    visualizer.plot_tour(tour_nn, ax=ax, title="Nearest Neighbor Solution", color='blue')
    plt.tight_layout()
    plt.savefig('results/demo_nn.png', dpi=150, bbox_inches='tight')
    print("   Plot saved to results/demo_nn.png")
    plt.close()
    
    # 2-opt
    print("2. 2-opt Improvement:")
    print("   Strategy: Start with NN solution, then swap edges to improve")
    print("   Running...")
    
    tour_2opt, dist_2opt, time_2opt, history = heuristic_solver.two_opt(tour_nn, verbose=True)
    
    print(f"   ✓ Improved solution found!")
    print(f"     Improved distance: {dist_2opt:.2f}")
    print(f"     Improvement: {dist_nn - dist_2opt:.2f} ({((dist_nn - dist_2opt)/dist_nn*100):.1f}% better)")
    print(f"     Runtime: {time_2opt*1000:.4f} milliseconds")
    print(f"     Number of improvements: {len(history) - 1}")
    print()
    
    # Visualize 2-opt
    fig, ax = plt.subplots(figsize=(10, 8))
    visualizer.plot_tour(tour_2opt, ax=ax, title="2-opt Improved Solution", color='purple')
    plt.tight_layout()
    plt.savefig('results/demo_2opt.png', dpi=150, bbox_inches='tight')
    print("   Plot saved to results/demo_2opt.png")
    plt.close()
    
    # Combined
    print("3. Combined (NN + 2-opt):")
    print("   Strategy: Nearest Neighbor, then 2-opt improvement")
    print("   Running...")
    
    tour_combined, dist_combined, time_combined = heuristic_solver.nearest_neighbor_plus_2opt()
    
    print(f"   ✓ Best heuristic solution found!")
    print(f"     Distance: {dist_combined:.2f}")
    print(f"     Runtime: {time_combined*1000:.4f} milliseconds")
    print()
    
    # Visualize combined
    fig, ax = plt.subplots(figsize=(10, 8))
    visualizer.plot_tour(tour_combined, ax=ax, title="Combined Solution (NN + 2-opt)", color='orange')
    plt.tight_layout()
    plt.savefig('results/demo_combined.png', dpi=150, bbox_inches='tight')
    print("   Plot saved to results/demo_combined.png")
    plt.close()
    
    # Comparison
    print("4. Comparison:")
    visualizer.compare_solutions(
        [tour_nn, tour_2opt, tour_combined],
        titles=["Nearest Neighbor", "2-opt Improved", "NN + 2-opt"],
        save_path='results/demo_comparison.png'
    )
    print()
    
    return tour_nn, dist_nn, tour_2opt, dist_2opt, tour_combined, dist_combined


def demo_part4_performance(instance):
    """Part 4: Performance Analysis"""
    print_section("PART 4: Performance Analysis")
    
    print("Running performance benchmarks...")
    print("(This will test multiple sizes and generate plots)")
    print()
    
    from tsp_benchmark import TSPBenchmark
    
    benchmark = TSPBenchmark()
    n_values = [5, 8, 10, 12, 15, 20, 25, 30]
    
    print("Testing sizes:", n_values)
    print("This may take a few minutes...")
    print()
    
    df = benchmark.run_experiment(n_values, n_trials=3, exact_max_n=10)
    
    # Save results
    benchmark.save_results(df)
    
    # Generate plots
    benchmark.generate_all_plots(df)
    
    print()
    print("Performance analysis complete!")
    print("Check results/plots/ for generated plots:")
    print("  - runtime_comparison.png")
    print("  - solution_quality.png")
    print("  - scaling_analysis.png")
    print()
    
    # Show summary
    print("Summary Statistics (Average Runtime):")
    summary = df.groupby('n').agg({
        'nn_time': 'mean',
        'combined_time': 'mean',
        'exact_time': 'mean'
    })
    
    # Convert to milliseconds for better readability
    summary['nn_time_ms'] = (summary['nn_time'] * 1000).round(2)
    summary['combined_time_ms'] = (summary['combined_time'] * 1000).round(2)
    summary['exact_time_ms'] = (summary['exact_time'] * 1000).round(2)
    
    # Format output
    print("\nRuntime (milliseconds):")
    print(f"{'n':<5} {'NN':<12} {'NN+2opt':<12} {'Exact':<12}")
    print("-" * 45)
    for n in summary.index:
        nn = f"{summary.loc[n, 'nn_time_ms']:.2f}" if not pd.isna(summary.loc[n, 'nn_time_ms']) else "N/A"
        combined = f"{summary.loc[n, 'combined_time_ms']:.2f}" if not pd.isna(summary.loc[n, 'combined_time_ms']) else "N/A"
        exact = f"{summary.loc[n, 'exact_time_ms']:.2f}" if not pd.isna(summary.loc[n, 'exact_time_ms']) else "N/A"
        print(f"{n:<5} {nn:<12} {combined:<12} {exact:<12}")
    
    # Show solution quality for instances with exact solutions
    if df['exact_distance'].notna().any():
        print("\nSolution Quality (Distance Ratio vs Optimal):")
        quality_summary = df[df['exact_distance'].notna()].groupby('n').agg({
            'nn_ratio': 'mean',
            '2opt_ratio': 'mean',
            'combined_ratio': 'mean'
        })
        print(f"{'n':<5} {'NN':<10} {'2-opt':<10} {'NN+2opt':<10}")
        print("-" * 40)
        for n in quality_summary.index:
            nn_ratio = f"{quality_summary.loc[n, 'nn_ratio']:.3f}"
            opt_ratio = f"{quality_summary.loc[n, '2opt_ratio']:.3f}"
            combined_ratio = f"{quality_summary.loc[n, 'combined_ratio']:.3f}"
            print(f"{n:<5} {nn_ratio:<10} {opt_ratio:<10} {combined_ratio:<10}")
    print()


def demo_part5_scaling(random_seed=None):
    """Part 5: Scaling Demonstration"""
    print_section("PART 5: Scaling Demonstration")
    
    print("Demonstrating how algorithms scale with problem size...")
    print()
    
    if random_seed is None:
        random_seed = random.randint(1, 1000000)
    
    sizes = [15, 20, 30]
    
    for i, n in enumerate(sizes):
        # Use different seeds for each size to show variety
        size_seed = random_seed + i * 100
        print(f"Testing with {n} cities (seed: {size_seed})...")
        generator = TSPGenerator(seed=size_seed)
        instance = generator.generate_random(n, seed=size_seed)
        
        heuristic_solver = TSPHeuristic(instance['cities'], instance['distance_matrix'])
        
        start = time.time()
        tour, dist, _ = heuristic_solver.nearest_neighbor_plus_2opt()
        elapsed = time.time() - start
        
        print(f"  ✓ Solution found in {elapsed*1000:.2f}ms")
        print(f"  Distance: {dist:.2f}")
        print()
        
        # Visualize
        visualizer = TSPVisualizer(instance['cities'], instance['distance_matrix'])
        fig, ax = plt.subplots(figsize=(10, 8))
        visualizer.plot_tour(tour, ax=ax, title=f"TSP Solution ({n} cities)", color='blue')
        plt.tight_layout()
        plt.savefig(f'results/demo_scaling_{n}.png', dpi=150, bbox_inches='tight')
        print(f"  Plot saved to results/demo_scaling_{n}.png")
        plt.close()
        print()


def main():
    """Run the complete demo."""
    print("\n" + "="*70)
    print("  TSP PROJECT - INTERACTIVE DEMO")
    print("="*70)
    
    # Create results directory
    os.makedirs('results', exist_ok=True)
    os.makedirs('results/plots', exist_ok=True)
    
    try:
        # Generate a random seed for this demo run
        demo_seed = random.randint(1, 1000000)
        print(f"Demo seed: {demo_seed} (each run will use a different random map)\n")
        
        # Part 1
        instance, visualizer, random_seed = demo_part1_introduction(demo_seed)
        input("\nPress Enter to continue to Part 2...")
        
        # Part 2 (uses the same instance from Part 1)
        instance, visualizer, tour_exact, dist_exact = demo_part2_exact_algorithm(instance, visualizer, random_seed)
        input("\nPress Enter to continue to Part 3...")
        
        # Part 3
        tour_nn, dist_nn, tour_2opt, dist_2opt, tour_combined, dist_combined = demo_part3_heuristics(instance, visualizer)
        input("\nPress Enter to continue to Part 4...")
        
        # Part 4
        demo_part4_performance(instance)
        input("\nPress Enter to continue to Part 5...")
        
        # Part 5
        demo_part5_scaling(demo_seed)
        
        print_section("DEMO COMPLETE")
        print("All results and plots have been saved to the results/ directory.")
        print("You can now use these for your presentation!")
        
    except KeyboardInterrupt:
        print("\n\nDemo interrupted by user.")
    except Exception as e:
        print(f"\n\nError during demo: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()

