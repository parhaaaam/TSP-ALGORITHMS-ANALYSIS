"""
TSP Instance Generator
Generates Traveling Salesman Problem instances with controllable parameters.
"""

import numpy as np
import json
import os


class TSPGenerator:
    """Generates TSP problem instances."""
    
    def __init__(self, seed=None):
        """Initialize generator with optional random seed."""
        if seed is not None:
            np.random.seed(seed)
    
    def generate_random(self, n, x_range=(0, 100), y_range=(0, 100), seed=None):
        """
        Generate random TSP instance with n cities.
        
        Args:
            n: Number of cities
            x_range: Tuple (min, max) for x coordinates
            y_range: Tuple (min, max) for y coordinates
            seed: Random seed for reproducibility
            
        Returns:
            Dictionary with cities and distance matrix
        """
        if seed is not None:
            np.random.seed(seed)
        
        # Generate random city coordinates
        cities = np.random.uniform(
            low=[x_range[0], y_range[0]],
            high=[x_range[1], y_range[1]],
            size=(n, 2)
        )
        
        # Calculate Euclidean distance matrix
        distance_matrix = self._calculate_distance_matrix(cities)
        
        return {
            'n': n,
            'cities': cities.tolist(),
            'distance_matrix': distance_matrix.tolist(),
            'type': 'random',
            'x_range': x_range,
            'y_range': y_range
        }
    
    def generate_clustered(self, n, n_clusters=3, cluster_radius=20, seed=None):
        """
        Generate clustered TSP instance (cities grouped in clusters).
        
        Args:
            n: Total number of cities
            n_clusters: Number of clusters
            cluster_radius: Radius of each cluster
            seed: Random seed
            
        Returns:
            Dictionary with cities and distance matrix
        """
        if seed is not None:
            np.random.seed(seed)
        
        cities = []
        # Generate cluster centers
        centers = np.random.uniform(0, 100, size=(n_clusters, 2))
        
        # Distribute cities among clusters
        cities_per_cluster = n // n_clusters
        remaining = n % n_clusters
        
        for i in range(n_clusters):
            count = cities_per_cluster + (1 if i < remaining else 0)
            center = centers[i]
            
            # Generate cities around cluster center
            angles = np.random.uniform(0, 2 * np.pi, count)
            radii = np.random.uniform(0, cluster_radius, count)
            
            cluster_cities = center + np.column_stack([
                radii * np.cos(angles),
                radii * np.sin(angles)
            ])
            
            cities.extend(cluster_cities)
        
        cities = np.array(cities)
        
        # Calculate distance matrix
        distance_matrix = self._calculate_distance_matrix(cities)
        
        return {
            'n': n,
            'cities': cities.tolist(),
            'distance_matrix': distance_matrix.tolist(),
            'type': 'clustered',
            'n_clusters': n_clusters,
            'cluster_radius': cluster_radius
        }
    
    def generate_grid(self, n, grid_size=10, seed=None):
        """
        Generate TSP instance on a grid.
        
        Args:
            n: Number of cities
            grid_size: Size of grid (grid_size x grid_size)
            seed: Random seed
            
        Returns:
            Dictionary with cities and distance matrix
        """
        if seed is not None:
            np.random.seed(seed)
        
        # Generate all grid points
        x = np.linspace(0, 100, grid_size)
        y = np.linspace(0, 100, grid_size)
        grid_points = np.array([[xi, yi] for xi in x for yi in y])
        
        # Randomly select n points
        indices = np.random.choice(len(grid_points), n, replace=False)
        cities = grid_points[indices]
        
        # Calculate distance matrix
        distance_matrix = self._calculate_distance_matrix(cities)
        
        return {
            'n': n,
            'cities': cities.tolist(),
            'distance_matrix': distance_matrix.tolist(),
            'type': 'grid',
            'grid_size': grid_size
        }
    
    def _calculate_distance_matrix(self, cities):
        """Calculate Euclidean distance matrix between all cities."""
        n = len(cities)
        distance_matrix = np.zeros((n, n))
        
        for i in range(n):
            for j in range(n):
                if i != j:
                    distance_matrix[i][j] = np.sqrt(
                        np.sum((cities[i] - cities[j]) ** 2)
                    )
        
        return distance_matrix
    
    def save_instance(self, instance, filename):
        """Save TSP instance to JSON file."""
        os.makedirs('results/instances', exist_ok=True)
        filepath = os.path.join('results/instances', filename)
        with open(filepath, 'w') as f:
            json.dump(instance, f, indent=2)
        print(f"Instance saved to {filepath}")
    
    def load_instance(self, filename):
        """Load TSP instance from JSON file."""
        filepath = os.path.join('results/instances', filename)
        with open(filepath, 'r') as f:
            return json.load(f)


if __name__ == "__main__":
    # Example usage
    generator = TSPGenerator(seed=42)
    
    # Generate different types of instances
    print("Generating random instance...")
    random_instance = generator.generate_random(10, seed=42)
    generator.save_instance(random_instance, "random_10.json")
    
    print("\nGenerating clustered instance...")
    clustered_instance = generator.generate_clustered(15, n_clusters=3, seed=42)
    generator.save_instance(clustered_instance, "clustered_15.json")
    
    print("\nGenerating grid instance...")
    grid_instance = generator.generate_grid(12, grid_size=5, seed=42)
    generator.save_instance(grid_instance, "grid_12.json")

