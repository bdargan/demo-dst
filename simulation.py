import random

def dice_roll_simulation(num_rolls, seed=None):
    """Simulate rolling a six-sided die num_rolls times.
    
    Args:
        num_rolls (int): Number of dice rolls
        seed (int, optional): Random seed for deterministic results
        
    Returns:
        dict: Simulation results with sum, average, and roll list
    """
    if seed is not None:
        random.seed(seed)
    
    rolls = [random.randint(1, 6) for _ in range(num_rolls)]
    return {
        'sum': sum(rolls),
        'average': sum(rolls) / num_rolls,
        'rolls': rolls
    }

def queue_simulation(num_customers, seed=None):
    """Simulate an M/M/1 queue with exponential interarrival and service times.
    
    Args:
        num_customers (int): Number of customers to simulate
        seed (int, optional): Random seed for deterministic results
        
    Returns:
        dict: Simulation metrics (avg_wait, utilization, max_wait, total_simulated_time)
    """
    if seed is not None:
        random.seed(seed)
    
    # Parameters: interarrival mean=1.0s, service mean=0.8s (rate=1.25)
    interarrival_rate = 1.0
    service_rate = 1.25
    
    current_time = 0.0
    server_free_time = 0.0
    total_busy_time = 0.0
    wait_times = []
    
    for i in range(num_customers):
        # Generate interarrival time
        interarrival = random.expovariate(interarrival_rate)
        current_time += interarrival
        
        # Generate service time for this customer
        service_time = random.expovariate(service_rate)
        
        # Calculate wait time
        if current_time < server_free_time:
            wait_time = server_free_time - current_time
        else:
            wait_time = 0.0
        
        # Update server free time
        server_free_time = max(current_time, server_free_time) + service_time
        total_busy_time += service_time
        wait_times.append(wait_time)
    
    # Calculate metrics
    total_simulated_time = current_time
    avg_wait = sum(wait_times) / len(wait_times) if wait_times else 0
    utilization = total_busy_time / total_simulated_time if total_simulated_time > 0 else 0
    max_wait = max(wait_times) if wait_times else 0
    
    return {
        'avg_wait': avg_wait,
        'utilization': utilization,
        'max_wait': max_wait,
        'total_simulated_time': total_simulated_time,
        'wait_times': wait_times
    }
