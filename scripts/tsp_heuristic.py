"""
Heuristic Algorithms for TSP
Implements fast approximation algorithms: Nearest Neighbor, 2-opt, and combinations.
"""

import numpy as np
import time
import random


class TSPHeuristic:
    """Heuristic algorithms for solving TSP."""
    
    def __init__(self, cities, distance_matrix):
        """
        Initialize with TSP instance.
        
        Args:
            cities: Array of city coordinates (n x 2)
            distance_matrix: Precomputed distance matrix (n x n)
        """
        self.cities = np.array(cities)
        self.distance_matrix = np.array(distance_matrix)
        self.n = len(cities)
    
    def nearest_neighbor(self, start_city=0):
        """
        Solve TSP using Nearest Neighbor heuristic.
        Always go to the nearest unvisited city.
        
        Args:
            start_city: Starting city index
            
        Returns:
            tuple: (tour, distance, runtime)
        """
        start_time = time.time()
        
        tour = [start_city]
        unvisited = set(range(self.n)) - {start_city}
        current = start_city
        
        while unvisited:
            # Find nearest unvisited city
            nearest = min(unvisited, key=lambda x: self.distance_matrix[current][x])
            tour.append(nearest)
            unvisited.remove(nearest)
            current = nearest
        
        # Return to start
        tour.append(start_city)
        
        distance = self._calculate_tour_distance(tour)
        runtime = time.time() - start_time
        
        return tour, distance, runtime
    
    def two_opt(self, initial_tour=None, max_iterations=1000, verbose=False):
        """
        Improve a tour using 2-opt local search.
        Tries swapping edges to reduce tour length.
        
        Args:
            initial_tour: Starting tour (if None, uses nearest neighbor)
            max_iterations: Maximum number of iterations
            verbose: If True, returns improvement history
            
        Returns:
            tuple: (tour, distance, runtime, [improvement_history])
        """
        start_time = time.time()
        
        # Start with nearest neighbor if no initial tour provided
        if initial_tour is None:
            initial_tour, _, _ = self.nearest_neighbor()
        
        tour = initial_tour[:-1].copy()  # Remove last city (duplicate of first)
        best_distance = self._calculate_tour_distance(tour + [tour[0]])
        improvement_history = [best_distance]
        
        improved = True
        iterations = 0
        
        while improved and iterations < max_iterations:
            improved = False
            best_swap = None
            best_improvement = 0
            
            # Try all possible 2-opt swaps
            for i in range(len(tour)):
                for j in range(i + 2, len(tour)):
                    if j - i == 1:
                        continue
                    
                    # Calculate improvement from swapping edges
                    old_dist = (self.distance_matrix[tour[i]][tour[(i+1) % len(tour)]] +
                               self.distance_matrix[tour[j]][tour[(j+1) % len(tour)]])
                    
                    new_dist = (self.distance_matrix[tour[i]][tour[j]] +
                               self.distance_matrix[tour[(i+1) % len(tour)]][tour[(j+1) % len(tour)]])
                    
                    improvement = old_dist - new_dist
                    
                    if improvement > best_improvement:
                        best_improvement = improvement
                        best_swap = (i, j)
            
            # Apply best swap if it improves
            if best_swap and best_improvement > 0:
                i, j = best_swap
                # Reverse segment between i+1 and j
                tour[i+1:j+1] = tour[i+1:j+1][::-1]
                improved = True
                iterations += 1
                
                new_distance = self._calculate_tour_distance(tour + [tour[0]])
                best_distance = new_distance
                improvement_history.append(best_distance)
        
        # Add return to start
        final_tour = tour + [tour[0]]
        runtime = time.time() - start_time
        
        if verbose:
            return final_tour, best_distance, runtime, improvement_history
        return final_tour, best_distance, runtime
    
    def nearest_neighbor_plus_2opt(self, verbose=False):
        """
        Combine Nearest Neighbor with 2-opt improvement.
        This is usually the best heuristic approach.
        
        Args:
            verbose: If True, returns improvement history from 2-opt
            
        Returns:
            tuple: (tour, distance, runtime, [improvement_history])
        """
        # First get nearest neighbor solution
        nn_tour, nn_distance, nn_time = self.nearest_neighbor()
        
        # Then improve with 2-opt
        if verbose:
            tour, distance, opt_time, history = self.two_opt(nn_tour, verbose=True)
            return tour, distance, nn_time + opt_time, history
        
        tour, distance, opt_time = self.two_opt(nn_tour)
        return tour, distance, nn_time + opt_time
    
    def _calculate_tour_distance(self, tour):
        """Calculate total distance of a tour."""
        distance = 0
        for i in range(len(tour) - 1):
            distance += self.distance_matrix[tour[i]][tour[i + 1]]
        return distance


if __name__ == "__main__":
    # Example usage
    from tsp_generator import TSPGenerator
    
    generator = TSPGenerator(seed=42)
    instance = generator.generate_random(20, seed=42)
    
    solver = TSPHeuristic(instance['cities'], instance['distance_matrix'])
    
    print("Solving with Nearest Neighbor...")
    tour, distance, runtime = solver.nearest_neighbor()
    print(f"Tour: {tour}")
    print(f"Distance: {distance:.2f}")
    print(f"Runtime: {runtime:.6f} seconds\n")
    
    print("Improving with 2-opt...")
    tour2, distance2, runtime2, history = solver.two_opt(tour, verbose=True)
    print(f"Improved tour: {tour2}")
    print(f"Improved distance: {distance2:.2f}")
    print(f"Improvement: {distance - distance2:.2f}")
    print(f"Runtime: {runtime2:.6f} seconds")
    print(f"Improvement history: {history[:10]}...")  # Show first 10

