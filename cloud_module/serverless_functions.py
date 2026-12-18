import time
import random

def user_login_function(ip_address, is_attack=False):
    """Simulates a user login serverless function."""
    start_time = time.time()
    
    # Normal behavior
    if not is_attack:
        execution_time = random.uniform(0.1, 0.5) # Fast execution
        memory_usage = random.uniform(128, 256) # Normal memory
        error_flag = 1 if random.random() < 0.05 else 0 # 5% normal error rate
    # Attack behavior (Brute Force / Credential Stuffing)
    else:
        execution_time = random.uniform(0.5, 2.0) # Slower due to rate limiting or DB locks
        memory_usage = random.uniform(256, 512) # Higher memory
        error_flag = 1 if random.random() < 0.8 else 0 # 80% error rate (failed logins)

    time.sleep(execution_time / 100)  # Sleeping for a fraction to simulate without blocking forever
    actual_exec_time = time.time() - start_time + execution_time
    
    return {
        "function_name": "user_login_function",
        "execution_time": round(actual_exec_time, 4),
        "memory_usage": round(memory_usage, 2),
        "error_flag": error_flag,
        "request_ip": ip_address
    }

def payment_processing_function(ip_address, is_attack=False):
    """Simulates a payment processing serverless function."""
    start_time = time.time()
    
    if not is_attack:
        execution_time = random.uniform(0.5, 1.5)
        memory_usage = random.uniform(256, 512)
        error_flag = 1 if random.random() < 0.02 else 0
    # Attack behavior (Carding / Fraud)
    else:
        execution_time = random.uniform(1.5, 4.0)
        memory_usage = random.uniform(512, 1024)
        error_flag = 1 if random.random() < 0.9 else 0 

    time.sleep(execution_time / 100)
    actual_exec_time = time.time() - start_time + execution_time

    return {
        "function_name": "payment_processing_function",
        "execution_time": round(actual_exec_time, 4),
        "memory_usage": round(memory_usage, 2),
        "error_flag": error_flag,
        "request_ip": ip_address
    }

def data_fetch_function(ip_address, is_attack=False):
    """Simulates a data fetching serverless function."""
    start_time = time.time()
    
    if not is_attack:
        execution_time = random.uniform(0.2, 0.8)
        memory_usage = random.uniform(128, 256)
        error_flag = 1 if random.random() < 0.01 else 0
    # Attack behavior (Data exfiltration / DoS)
    else:
        execution_time = random.uniform(2.0, 5.0) # Heavy DB load
        memory_usage = random.uniform(1024, 2048) # Memory spike
        error_flag = 1 if random.random() < 0.5 else 0

    time.sleep(execution_time / 100)
    actual_exec_time = time.time() - start_time + execution_time

    return {
        "function_name": "data_fetch_function",
        "execution_time": round(actual_exec_time, 4),
        "memory_usage": round(memory_usage, 2),
        "error_flag": error_flag,
        "request_ip": ip_address
    }
