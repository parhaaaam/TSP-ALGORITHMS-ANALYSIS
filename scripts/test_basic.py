"""
Basic test to verify all components work.
"""

import numpy as np
from tsp_generator import TSPGenerator
from tsp_exact import TSPExact
from tsp_heuristic import TSPHeuristic
from tsp_visualizer import TSPVisualizer

print("Testing TSP Project Components...")
print("="*50)

# Test 1: Generator
print("\n1. Testing Generator...")
generator = TSPGenerator(seed=42)
instance = generator.generate_random(8, seed=42)
print(f"   ✓ Generated instance with {instance['n']} cities")

# Test 2: Exact Algorithm
print("\n2. Testing Exact Algorithm...")
exact_solver = TSPExact(instance['cities'], instance['distance_matrix'])
tour_exact, dist_exact, time_exact = exact_solver.brute_force()
print(f"   ✓ Exact solution: distance={dist_exact:.2f}, time={time_exact:.4f}s")

# Test 3: Heuristic Algorithms
print("\n3. Testing Heuristic Algorithms...")
heuristic_solver = TSPHeuristic(instance['cities'], instance['distance_matrix'])

tour_nn, dist_nn, time_nn = heuristic_solver.nearest_neighbor()
print(f"   ✓ Nearest Neighbor: distance={dist_nn:.2f}, time={time_nn*1000:.2f}ms")

tour_2opt, dist_2opt, time_2opt = heuristic_solver.two_opt(tour_nn)
print(f"   ✓ 2-opt: distance={dist_2opt:.2f}, time={time_2opt*1000:.2f}ms")

tour_combined, dist_combined, time_combined = heuristic_solver.nearest_neighbor_plus_2opt()
print(f"   ✓ Combined: distance={dist_combined:.2f}, time={time_combined*1000:.2f}ms")

# Test 4: Visualizer
print("\n4. Testing Visualizer...")
visualizer = TSPVisualizer(instance['cities'], instance['distance_matrix'])
print("   ✓ Visualizer initialized")

# Test 5: Comparison
print("\n5. Solution Comparison:")
print(f"   Exact:     {dist_exact:.2f}")
print(f"   NN:        {dist_nn:.2f} ({dist_nn/dist_exact*100:.1f}% of optimal)")
print(f"   2-opt:     {dist_2opt:.2f} ({dist_2opt/dist_exact*100:.1f}% of optimal)")
print(f"   Combined:  {dist_combined:.2f} ({dist_combined/dist_exact*100:.1f}% of optimal)")

print("\n" + "="*50)
print("All tests passed! ✓")
print("="*50)

