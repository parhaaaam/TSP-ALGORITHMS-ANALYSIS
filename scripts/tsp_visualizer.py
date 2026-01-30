"""
Visualization for TSP
Plots cities, routes, and animates improvements.
"""

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from matplotlib.patches import FancyBboxPatch


class TSPVisualizer:
    """Visualization tools for TSP solutions."""
    
    def __init__(self, cities, distance_matrix):
        """
        Initialize visualizer.
        
        Args:
            cities: Array of city coordinates (n x 2)
            distance_matrix: Precomputed distance matrix (n x n)
        """
        self.cities = np.array(cities)
        self.distance_matrix = np.array(distance_matrix)
        self.n = len(cities)
    
    def plot_cities(self, ax=None, title="TSP Cities", show_labels=True):
        """
        Plot cities as points.
        
        Args:
            ax: Matplotlib axes (if None, creates new figure)
            title: Plot title
            show_labels: Whether to show city numbers
            
        Returns:
            Matplotlib axes
        """
        if ax is None:
            fig, ax = plt.subplots(figsize=(10, 8))
        
        # Plot cities
        ax.scatter(self.cities[:, 0], self.cities[:, 1], 
                  c='red', s=100, zorder=3, edgecolors='black', linewidths=1.5)
        
        if show_labels:
            for i, (x, y) in enumerate(self.cities):
                ax.annotate(str(i), (x, y), xytext=(5, 5), 
                           textcoords='offset points', fontsize=10, fontweight='bold')
        
        ax.set_xlabel('X Coordinate', fontsize=12)
        ax.set_ylabel('Y Coordinate', fontsize=12)
        ax.set_title(title, fontsize=14, fontweight='bold')
        ax.grid(True, alpha=0.3)
        ax.set_aspect('equal', adjustable='box')
        
        return ax
    
    def plot_tour(self, tour, ax=None, title="TSP Tour", color='blue', 
                  linewidth=2, alpha=0.7, show_distance=True):
        """
        Plot a TSP tour (route connecting cities).
        
        Args:
            tour: List of city indices in order
            ax: Matplotlib axes (if None, creates new figure)
            title: Plot title
            color: Line color
            linewidth: Line width
            alpha: Line transparency
            show_distance: Whether to show total distance in title
            
        Returns:
            Matplotlib axes
        """
        if ax is None:
            fig, ax = plt.subplots(figsize=(10, 8))
        
        # Plot cities
        ax.scatter(self.cities[:, 0], self.cities[:, 1], 
                  c='red', s=100, zorder=3, edgecolors='black', linewidths=1.5)
        
        # Plot tour
        tour_cities = self.cities[tour]
        ax.plot(tour_cities[:, 0], tour_cities[:, 1], 
               color=color, linewidth=linewidth, alpha=alpha, zorder=2)
        
        # Add arrows to show direction
        for i in range(len(tour) - 1):
            start = tour_cities[i]
            end = tour_cities[i + 1]
            dx = end[0] - start[0]
            dy = end[1] - start[1]
            ax.arrow(start[0], start[1], dx * 0.8, dy * 0.8,
                    head_width=2, head_length=2, fc=color, ec=color, alpha=alpha)
        
        # Calculate and show distance
        distance = self._calculate_tour_distance(tour)
        if show_distance:
            title += f" (Distance: {distance:.2f})"
        
        # Add city labels
        for i, (x, y) in enumerate(self.cities):
            ax.annotate(str(i), (x, y), xytext=(5, 5), 
                       textcoords='offset points', fontsize=10, fontweight='bold')
        
        ax.set_xlabel('X Coordinate', fontsize=12)
        ax.set_ylabel('Y Coordinate', fontsize=12)
        ax.set_title(title, fontsize=14, fontweight='bold')
        ax.grid(True, alpha=0.3)
        ax.set_aspect('equal', adjustable='box')
        
        return ax
    
    def compare_solutions(self, solutions, titles=None, save_path=None):
        """
        Compare multiple solutions side by side.
        
        Args:
            solutions: List of tours
            titles: List of titles for each solution
            save_path: Path to save figure (if None, shows plot)
        """
        n_solutions = len(solutions)
        fig, axes = plt.subplots(1, n_solutions, figsize=(6 * n_solutions, 6))
        
        if n_solutions == 1:
            axes = [axes]
        
        colors = ['blue', 'green', 'purple', 'orange', 'brown']
        
        for i, (tour, ax) in enumerate(zip(solutions, axes)):
            distance = self._calculate_tour_distance(tour)
            color = colors[i % len(colors)]
            title = titles[i] if titles else f"Solution {i+1}"
            title += f"\nDistance: {distance:.2f}"
            
            self.plot_tour(tour, ax=ax, title=title, color=color, show_distance=False)
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=150, bbox_inches='tight')
            print(f"Comparison saved to {save_path}")
        else:
            plt.show()
    
    def animate_2opt_improvement(self, initial_tour, improvement_history, 
                                interval=200, save_path=None):
        """
        Animate 2-opt improvements step by step.
        
        Args:
            initial_tour: Starting tour
            improvement_history: List of distances after each improvement
            interval: Animation frame interval in milliseconds
            save_path: Path to save animation (if None, shows animation)
        """
        from tsp_heuristic import TSPHeuristic
        
        solver = TSPHeuristic(self.cities, self.distance_matrix)
        current_tour = initial_tour[:-1].copy()
        
        fig, ax = plt.subplots(figsize=(10, 8))
        
        def animate(frame):
            ax.clear()
            
            # Reconstruct tour at this frame (simplified - shows improvement)
            # In real implementation, you'd track the actual tour at each step
            tour = initial_tour
            
            distance = improvement_history[min(frame, len(improvement_history) - 1)]
            
            self.plot_tour(tour, ax=ax, 
                          title=f"2-opt Improvement (Step {frame})\nDistance: {distance:.2f}",
                          color='blue', show_distance=False)
            
            # Add progress text
            progress = min(frame / len(improvement_history), 1.0) * 100
            ax.text(0.02, 0.98, f"Progress: {progress:.1f}%", 
                   transform=ax.transAxes, fontsize=12,
                   verticalalignment='top', bbox=dict(boxstyle='round', 
                   facecolor='wheat', alpha=0.5))
        
        anim = animation.FuncAnimation(fig, animate, frames=len(improvement_history),
                                       interval=interval, repeat=True)
        
        if save_path:
            anim.save(save_path, writer='pillow', fps=5)
            print(f"Animation saved to {save_path}")
        else:
            plt.show()
        
        return anim
    
    def _calculate_tour_distance(self, tour):
        """Calculate total distance of a tour."""
        distance = 0
        for i in range(len(tour) - 1):
            distance += self.distance_matrix[tour[i]][tour[i + 1]]
        return distance


if __name__ == "__main__":
    # Example usage
    from tsp_generator import TSPGenerator
    from tsp_heuristic import TSPHeuristic
    
    generator = TSPGenerator(seed=42)
    instance = generator.generate_random(15, seed=42)
    
    visualizer = TSPVisualizer(instance['cities'], instance['distance_matrix'])
    
    # Plot cities
    visualizer.plot_cities(title="Example TSP Instance (15 cities)")
    plt.savefig('results/example_cities.png', dpi=150, bbox_inches='tight')
    plt.close()
    
    # Solve and plot
    solver = TSPHeuristic(instance['cities'], instance['distance_matrix'])
    tour, distance, _ = solver.nearest_neighbor_plus_2opt()
    
    visualizer.plot_tour(tour, title="TSP Solution")
    plt.savefig('results/example_solution.png', dpi=150, bbox_inches='tight')
    plt.close()
    
    print("Example visualizations created!")

