import unittest
import time
from simulation import dice_roll_simulation, queue_simulation

class TestSimulations(unittest.TestCase):
    
    def test_dice_deterministic(self):
        """Test that dice simulation produces identical results with same seed."""
        result1 = dice_roll_simulation(10, seed=42)
        result2 = dice_roll_simulation(10, seed=42)
        
        self.assertEqual(result1['sum'], result2['sum'])
        self.assertEqual(result1['average'], result2['average'])
        self.assertEqual(result1['rolls'], result2['rolls'])
    
    def test_queue_deterministic(self):
        """Test that queue simulation produces identical results with same seed."""
        result1 = queue_simulation(100, seed=42)
        result2 = queue_simulation(100, seed=42)
        
        self.assertAlmostEqual(result1['avg_wait'], result2['avg_wait'], places=7)
        self.assertAlmostEqual(result1['utilization'], result2['utilization'], places=7)
        self.assertAlmostEqual(result1['max_wait'], result2['max_wait'], places=7)
        self.assertAlmostEqual(result1['total_simulated_time'], result2['total_simulated_time'], places=7)
    
    def test_time_compression(self):
        """Test that simulation compresses time - long simulated time completes quickly."""
        start_time = time.time()
        
        # Run simulation that represents ~30 seconds of activity
        result = queue_simulation(1000, seed=42)
        
        end_time = time.time()
        execution_time = end_time - start_time
        
        # Assert execution completes in under 100ms despite simulating long time
        self.assertLess(execution_time, 0.1, 
                       f"Simulation took {execution_time:.3f}s, should be < 0.1s")
        
        # Assert simulated time is significant (represents real-world duration)
        self.assertGreater(result['total_simulated_time'], 10.0,
                          f"Simulated time {result['total_simulated_time']:.1f}s too short")

if __name__ == '__main__':
    unittest.main()