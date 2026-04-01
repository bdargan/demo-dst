#!/usr/bin/env python3
"""
Demo runner for deterministic simulation testing examples.

This script demonstrates the difference between seeded (deterministic) 
and unseeded (non-deterministic) simulation runs.
"""

from simulation import dice_roll_simulation, queue_simulation
import time

def demo_dice_rolls():
    """Demonstrate dice roll simulation with and without seeding."""
    print("=" * 50)
    print("DICE ROLL SIMULATION DEMO")
    print("=" * 50)
    
    print("\nUnseeded runs (results vary):")
    for i in range(5):
        result = dice_roll_simulation(10)
        print(f"Run {i+1}: sum = {result['sum']}, avg = {result['average']:.2f}")
    
    print("\nSeeded runs (results identical):")
    for i in range(5):
        result = dice_roll_simulation(10, seed=42)
        print(f"Run {i+1}: sum = {result['sum']}, avg = {result['average']:.2f}")

def demo_queue_simulation():
    """Demonstrate queue simulation with and without seeding."""
    print("\n" + "=" * 50)
    print("QUEUE SIMULATION DEMO")
    print("=" * 50)
    
    print("\nUnseeded runs (results vary):")
    for i in range(3):
        result = queue_simulation(50)
        print(f"Run {i+1}: avg_wait = {result['avg_wait']:.3f}s, "
              f"utilization = {result['utilization']:.3f}, "
              f"total_time = {result['total_simulated_time']:.1f}s")
    
    print("\nSeeded runs (results identical):")
    for i in range(3):
        result = queue_simulation(50, seed=42)
        print(f"Run {i+1}: avg_wait = {result['avg_wait']:.3f}s, "
              f"utilization = {result['utilization']:.3f}, "
              f"total_time = {result['total_simulated_time']:.1f}s")

def demo_time_compression():
    """Demonstrate time compression in simulation testing."""
    print("\n" + "=" * 50)
    print("TIME COMPRESSION DEMO")
    print("=" * 50)
    
    print("\nRunning simulation representing ~30 seconds of real activity...")
    start_time = time.time()
    
    result = queue_simulation(1000, seed=42)
    
    end_time = time.time()
    execution_time = end_time - start_time
    
    print(f"Simulated time: {result['total_simulated_time']:.1f} seconds")
    print(f"Actual execution time: {execution_time:.4f} seconds")
    print(".2f")
    print("✓ Time compression achieved - long simulations run quickly!")

if __name__ == '__main__':
    demo_dice_rolls()
    demo_queue_simulation()
    demo_time_compression()
    print("\n" + "=" * 50)
    print("Demo complete! Run tests with: uv run python -m unittest test_simulation.py")
    print("=" * 50)