# Deterministic Simulation Testing Examples

This project demonstrates 2 aspects of **deterministic simulation testing** using simple Python examples. Deterministic testing ensures that tests produce identical results on every run when given the same inputs, making debugging and CI/CD reliable.

- time
- randomness

Concurrency and failure injection is OOS.

## Key Concepts

### Deterministic Testing

- **Problem**: Traditional tests with randomness can fail intermittently, making debugging hard
- **Solution**: Use seeded random number generators to make "random" operations reproducible
- **Benefit**: Tests become reliable while still testing realistic scenarios

### Time Compression

- **Problem**: Real-world systems involve long time periods (network timeouts, user sessions)
- **Solution**: Simulations can represent hours/days of activity in seconds of execution
- **Benefit**: Fast test feedback while testing time-sensitive behavior

## Examples

### 1. Dice Roll Simulation

A simple simulation of rolling dice multiple times and calculating statistics.

```python
from simulation import dice_roll_simulation

# Unseeded - results vary between runs
result = dice_roll_simulation(10)
print(result['sum'])  # Different each time

# Seeded - results identical across runs
result = dice_roll_simulation(10, seed=42)
print(result['sum'])  # Always the same
```

### 2. Queue Simulation

An M/M/1 queue simulation modeling customer arrivals and service times.

```python
from simulation import queue_simulation

# Simulate 100 customers with deterministic results
result = queue_simulation(100, seed=42)
print(f"Average wait: {result['avg_wait']:.3f}s")
print(f"Server utilization: {result['utilization']:.3f}")
print(f"Total simulated time: {result['total_simulated_time']:.1f}s")
```

## Running the Examples

### Prerequisites

- Python 3.7+
- uv (for virtual environment management)

### Setup and Run

```bash
# Activate virtual environment (if not already active)
uv venv
source .venv/bin/activate  # or uv run for commands

# Run the demo
uv run python demo_runner.py

# Run tests
uv run python -m unittest test_simulation.py -v

# Run specific test
uv run python -m unittest test_simulation.TestSimulations.test_time_compression -v
```

### Test Output Examples

**Without seeding (non-deterministic):**

```
Run 1: sum = 35, avg = 3.50
Run 2: sum = 42, avg = 4.20
Run 3: sum = 28, avg = 2.80
```

**With seeding (deterministic):**

```
Run 1: sum = 38, avg = 3.80
Run 2: sum = 38, avg = 3.80
Run 3: sum = 38, avg = 3.80
```

**Time compression:**

```
Simulated time: 105.2 seconds
Actual execution time: 0.0012 seconds
Time compression ratio: 87666.67x
```

## Why This Matters

1. **Reproducible Failures**: Bugs in simulations can be reproduced exactly
2. **CI/CD Reliability**: Tests don't randomly fail in automated pipelines
3. **Performance Testing**: Simulate long-running scenarios quickly
4. **Debugging**: Step through the same "random" sequence repeatedly

## File Structure

- `simulation.py` - Core simulation functions
- `test_simulation.py` - Unit tests with deterministic assertions
- `demo_runner.py` - Interactive demo showing seeded vs unseeded behavior
- `README.md` - This documentation

## Extending the Examples

The queue simulation can be expanded to:

- Multiple servers (M/M/c queue)
- Priority queues
- Time-varying arrival rates
- Different service time distributions

For more complex simulations, consider libraries like SimPy, but these examples show the core concepts with minimal dependencies.

