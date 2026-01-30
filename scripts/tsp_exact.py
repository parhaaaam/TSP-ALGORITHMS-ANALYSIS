"""
Exact Algorithms for TSP
Implements brute force and branch-and-bound for finding optimal solutions.
"""

import numpy as np
import itertools
import time


class TSPExact:
    """Exact algorithms for solving TSP."""
    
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
    
    def brute_force(self):
        """
        Solve TSP using brute force (try all permutations).
        Only feasible for n <= 10.
        
        Returns:
            tuple: (best_tour, best_distance, runtime)
        """
        if self.n > 10:
            print(f"Warning: Brute force for n={self.n} will be very slow!")
            response = input("Continue anyway? (y/n): ")
            if response.lower() != 'y':
                return None, float('inf'), 0
        
        start_time = time.time()
        
        best_distance = float('inf')
        best_tour = None
        
        # Try all permutations starting from city 0
        # (we fix city 0 as start to reduce permutations by factor of n)
        for perm in itertools.permutations(range(1, self.n)):
            tour = [0] + list(perm) + [0]  # Start and end at city 0
            
            # Calculate total distance
            distance = self._calculate_tour_distance(tour)
            
            if distance < best_distance:
                best_distance = distance
                best_tour = tour.copy()
        
        runtime = time.time() - start_time
        
        return best_tour, best_distance, runtime
    
    def branch_and_bound(self, time_limit=60):
        """
        Solve TSP using branch-and-bound with simple lower bound.
        
        Args:
            time_limit: Maximum time in seconds
            
        Returns:
            tuple: (best_tour, best_distance, runtime)
        """
        start_time = time.time()
        
        best_distance = float('inf')
        best_tour = None
        
        # Simple branch-and-bound with minimum spanning tree lower bound
        # For now, we'll use a simplified version
        
        def lower_bound(visited, current_city):
            """Calculate lower bound for remaining cities."""
            if len(visited) == self.n:
                return self.distance_matrix[current_city][0]  # Return to start
            
            unvisited = [i for i in range(self.n) if i not in visited]
            
            if not unvisited:
                return self.distance_matrix[current_city][0]
            
            # Simple lower bound: minimum edge from current + minimum edges from unvisited
            min_from_current = min([self.distance_matrix[current_city][u] for u in unvisited])
            
            min_edges = []
            for u in unvisited:
                min_edge = float('inf')
                for v in range(self.n):
                    if v != u and (v not in visited or v == 0):
                        min_edge = min(min_edge, self.distance_matrix[u][v])
                min_edges.append(min_edge)
            
            return min_from_current + sum(min_edges) + self.distance_matrix[unvisited[0]][0]
        
        def backtrack(visited, current_city, current_distance):
            nonlocal best_distance, best_tour
            
            # Check time limit
            if time.time() - start_time > time_limit:
                return
            
            # Prune if lower bound exceeds best
            lb = lower_bound(visited, current_city)
            if current_distance + lb >= best_distance:
                return
            
            # Base case: all cities visited
            if len(visited) == self.n:
                # Return to start
                final_distance = current_distance + self.distance_matrix[current_city][0]
                if final_distance < best_distance:
                    best_distance = final_distance
                    best_tour = visited + [0]
                return
            
            # Try all unvisited cities
            for next_city in range(self.n):
                if next_city not in visited:
                    new_distance = current_distance + self.distance_matrix[current_city][next_city]
                    backtrack(visited + [next_city], next_city, new_distance)
        
        # Start from city 0
        backtrack([0], 0, 0)
        
        runtime = time.time() - start_time
        
        return best_tour, best_distance, runtime
    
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
    instance = generator.generate_random(8, seed=42)
    
    solver = TSPExact(instance['cities'], instance['distance_matrix'])
    
    print("Solving with brute force...")
    tour, distance, runtime = solver.brute_force()
    
    print(f"Optimal tour: {tour}")
    print(f"Optimal distance: {distance:.2f}")
    print(f"Runtime: {runtime:.4f} seconds")

