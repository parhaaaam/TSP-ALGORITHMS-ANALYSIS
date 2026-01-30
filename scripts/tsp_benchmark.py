"""
Benchmarking System for TSP
Runs experiments and generates performance data and plots.
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import time
import os
from tqdm import tqdm

from tsp_generator import TSPGenerator
from tsp_exact import TSPExact
from tsp_heuristic import TSPHeuristic


class TSPBenchmark:
    """Benchmarking system for TSP algorithms."""
    
    def __init__(self):
        self.results = []
        self.generator = TSPGenerator()
    
    def run_experiment(self, n_values, n_trials=5, exact_max_n=10, 
                      exact_time_limit=60, seed_base=42):
        """
        Run comprehensive experiments.
        
        Args:
            n_values: List of city counts to test
            n_trials: Number of trials per size
            exact_max_n: Maximum n for exact algorithm
            exact_time_limit: Time limit for exact algorithm (seconds)
            seed_base: Base seed for reproducibility
        """
        print("=" * 60)
        print("TSP Algorithm Benchmarking")
        print("=" * 60)
        
        all_results = []
        
        for n in tqdm(n_values, desc="Testing sizes"):
            print(f"\n{'='*60}")
            print(f"Testing with n = {n} cities")
            print(f"{'='*60}")
            
            for trial in range(n_trials):
                seed = seed_base + trial
                print(f"\nTrial {trial + 1}/{n_trials} (seed={seed})")
                
                # Generate instance
                instance = self.generator.generate_random(n, seed=seed)
                
                result = {
                    'n': n,
                    'trial': trial + 1,
                    'seed': seed
                }
                
                # Run heuristics (always run these)
                print("  Running Nearest Neighbor...")
                heuristic_nn = TSPHeuristic(instance['cities'], instance['distance_matrix'])
                tour_nn, dist_nn, time_nn = heuristic_nn.nearest_neighbor()
                result['nn_distance'] = dist_nn
                result['nn_time'] = time_nn
                
                print("  Running 2-opt...")
                tour_2opt, dist_2opt, time_2opt = heuristic_nn.two_opt(tour_nn)
                result['2opt_distance'] = dist_2opt
                result['2opt_time'] = time_2opt
                
                print("  Running NN + 2-opt...")
                tour_combined, dist_combined, time_combined = heuristic_nn.nearest_neighbor_plus_2opt()
                result['combined_distance'] = dist_combined
                result['combined_time'] = time_combined
                
                # Run exact algorithm (only for small instances)
                if n <= exact_max_n:
                    print("  Running exact algorithm...")
                    exact_solver = TSPExact(instance['cities'], instance['distance_matrix'])
                    
                    if n <= 8:
                        tour_exact, dist_exact, time_exact = exact_solver.brute_force()
                    else:
                        tour_exact, dist_exact, time_exact = exact_solver.branch_and_bound(
                            time_limit=exact_time_limit
                        )
                    
                    result['exact_distance'] = dist_exact
                    result['exact_time'] = time_exact
                    result['nn_ratio'] = dist_nn / dist_exact if dist_exact > 0 else None
                    result['2opt_ratio'] = dist_2opt / dist_exact if dist_exact > 0 else None
                    result['combined_ratio'] = dist_combined / dist_exact if dist_exact > 0 else None
                else:
                    result['exact_distance'] = None
                    result['exact_time'] = None
                    result['nn_ratio'] = None
                    result['2opt_ratio'] = None
                    result['combined_ratio'] = None
                
                all_results.append(result)
                
                # Print summary
                print(f"    NN: {dist_nn:.2f} ({time_nn*1000:.2f}ms)")
                print(f"    2-opt: {dist_2opt:.2f} ({time_2opt*1000:.2f}ms)")
                print(f"    Combined: {dist_combined:.2f} ({time_combined*1000:.2f}ms)")
                if 'exact_distance' in result and result['exact_distance']:
                    print(f"    Exact: {dist_exact:.2f} ({time_exact:.4f}s)")
        
        self.results = all_results
        return pd.DataFrame(all_results)
    
    def save_results(self, df, filename='data.csv'):
        """Save results to CSV."""
        os.makedirs('results', exist_ok=True)
        filepath = os.path.join('results', filename)
        df.to_csv(filepath, index=False)
        print(f"\nResults saved to {filepath}")
    
    def plot_runtime_comparison(self, df, save_path='results/plots/runtime_comparison.png'):
        """Plot runtime comparison."""
        os.makedirs('results/plots', exist_ok=True)
        
        # Group by n and calculate averages
        grouped = df.groupby('n').agg({
            'nn_time': 'mean',
            '2opt_time': 'mean',
            'combined_time': 'mean',
            'exact_time': 'mean'
        }).reset_index()
        
        fig, ax = plt.subplots(figsize=(10, 6))
        
        ax.plot(grouped['n'], grouped['nn_time'] * 1000, 'o-', label='Nearest Neighbor', linewidth=2)
        ax.plot(grouped['n'], grouped['2opt_time'] * 1000, 's-', label='2-opt', linewidth=2)
        ax.plot(grouped['n'], grouped['combined_time'] * 1000, '^-', label='NN + 2-opt', linewidth=2)
        
        # Only plot exact if we have data
        if grouped['exact_time'].notna().any():
            exact_data = grouped[grouped['exact_time'].notna()]
            ax.plot(exact_data['n'], exact_data['exact_time'] * 1000, 'd-', 
                   label='Exact', linewidth=2, color='red')
        
        ax.set_xlabel('Number of Cities (n)', fontsize=12)
        ax.set_ylabel('Runtime (milliseconds)', fontsize=12)
        ax.set_title('Runtime Comparison: Exact vs Heuristic Algorithms', fontsize=14, fontweight='bold')
        ax.legend(fontsize=11)
        ax.grid(True, alpha=0.3)
        ax.set_yscale('log')  # Log scale for better visualization
        
        plt.tight_layout()
        plt.savefig(save_path, dpi=150, bbox_inches='tight')
        print(f"Runtime plot saved to {save_path}")
        plt.close()
    
    def plot_solution_quality(self, df, save_path='results/plots/solution_quality.png'):
        """Plot solution quality comparison."""
        os.makedirs('results/plots', exist_ok=True)
        
        # Only use rows with exact solutions
        df_exact = df[df['exact_distance'].notna()].copy()
        
        if len(df_exact) == 0:
            print("No exact solutions available for quality comparison.")
            return
        
        grouped = df_exact.groupby('n').agg({
            'nn_ratio': 'mean',
            '2opt_ratio': 'mean',
            'combined_ratio': 'mean'
        }).reset_index()
        
        fig, ax = plt.subplots(figsize=(10, 6))
        
        ax.plot(grouped['n'], grouped['nn_ratio'], 'o-', label='Nearest Neighbor', linewidth=2)
        ax.plot(grouped['n'], grouped['2opt_ratio'], 's-', label='2-opt', linewidth=2)
        ax.plot(grouped['n'], grouped['combined_ratio'], '^-', label='NN + 2-opt', linewidth=2)
        ax.axhline(y=1.0, color='red', linestyle='--', label='Optimal (Exact)', linewidth=2)
        
        ax.set_xlabel('Number of Cities (n)', fontsize=12)
        ax.set_ylabel('Solution Quality (Distance Ratio)', fontsize=12)
        ax.set_title('Solution Quality: Heuristic vs Optimal', fontsize=14, fontweight='bold')
        ax.legend(fontsize=11)
        ax.grid(True, alpha=0.3)
        
        plt.tight_layout()
        plt.savefig(save_path, dpi=150, bbox_inches='tight')
        print(f"Quality plot saved to {save_path}")
        plt.close()
    
    def plot_scaling(self, df, save_path='results/plots/scaling_analysis.png'):
        """Plot scaling analysis."""
        os.makedirs('results/plots', exist_ok=True)
        
        grouped = df.groupby('n').agg({
            'nn_distance': 'mean',
            'combined_distance': 'mean',
            'exact_distance': 'mean'
        }).reset_index()
        
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
        
        # Distance scaling
        ax1.plot(grouped['n'], grouped['nn_distance'], 'o-', label='Nearest Neighbor', linewidth=2)
        ax1.plot(grouped['n'], grouped['combined_distance'], '^-', label='NN + 2-opt', linewidth=2)
        if grouped['exact_distance'].notna().any():
            exact_data = grouped[grouped['exact_distance'].notna()]
            ax1.plot(exact_data['n'], exact_data['exact_distance'], 'd-', 
                    label='Exact', linewidth=2, color='red')
        ax1.set_xlabel('Number of Cities (n)', fontsize=12)
        ax1.set_ylabel('Average Tour Distance', fontsize=12)
        ax1.set_title('Solution Distance vs Problem Size', fontsize=13, fontweight='bold')
        ax1.legend(fontsize=10)
        ax1.grid(True, alpha=0.3)
        
        # Runtime scaling
        grouped_time = df.groupby('n').agg({
            'nn_time': 'mean',
            'combined_time': 'mean',
            'exact_time': 'mean'
        }).reset_index()
        
        ax2.plot(grouped_time['n'], grouped_time['nn_time'] * 1000, 'o-', 
                label='Nearest Neighbor', linewidth=2)
        ax2.plot(grouped_time['n'], grouped_time['combined_time'] * 1000, '^-', 
                label='NN + 2-opt', linewidth=2)
        if grouped_time['exact_time'].notna().any():
            exact_time_data = grouped_time[grouped_time['exact_time'].notna()]
            ax2.plot(exact_time_data['n'], exact_time_data['exact_time'] * 1000, 'd-', 
                    label='Exact', linewidth=2, color='red')
        ax2.set_xlabel('Number of Cities (n)', fontsize=12)
        ax2.set_ylabel('Average Runtime (milliseconds)', fontsize=12)
        ax2.set_title('Runtime vs Problem Size', fontsize=13, fontweight='bold')
        ax2.legend(fontsize=10)
        ax2.grid(True, alpha=0.3)
        ax2.set_yscale('log')
        
        plt.tight_layout()
        plt.savefig(save_path, dpi=150, bbox_inches='tight')
        print(f"Scaling plot saved to {save_path}")
        plt.close()
    
    def generate_all_plots(self, df):
        """Generate all plots."""
        print("\nGenerating plots...")
        self.plot_runtime_comparison(df)
        self.plot_solution_quality(df)
        self.plot_scaling(df)
        print("All plots generated!")


if __name__ == "__main__":
    # Run benchmark
    benchmark = TSPBenchmark()
    
    # Test with various sizes
    n_values = [5, 8, 10, 12, 15, 20, 25, 30]
    
    df = benchmark.run_experiment(n_values, n_trials=3, exact_max_n=10)
    
    # Save results
    benchmark.save_results(df)
    
    # Generate plots
    benchmark.generate_all_plots(df)
    
    print("\n" + "="*60)
    print("Benchmarking complete!")
    print("="*60)

