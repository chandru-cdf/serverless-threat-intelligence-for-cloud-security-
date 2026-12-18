import csv
import random
import os
from datetime import datetime, timedelta
from .serverless_functions import user_login_function, payment_processing_function, data_fetch_function
from .attack_simulator import generate_attack_profile

# Normal user IPs
NORMAL_IPS = [f"192.168.1.{i}" for i in range(1, 50)] + [f"10.0.0.{i}" for i in range(1, 50)]

FUNCTIONS = [user_login_function, payment_processing_function, data_fetch_function]

def generate_logs(num_normal_records=1000, num_attacks=5, output_file="logs.csv"):
    """Generates serverless execution logs with mixed normal and attack traffic."""
    
    logs = []
    
    print("Generating normal traffic...")
    base_time = datetime.now()
    
    # Generate normal traffic
    for _ in range(num_normal_records):
        ip = random.choice(NORMAL_IPS)
        func = random.choice(FUNCTIONS)
        log_entry = func(ip, is_attack=False)
        
        # Random time within the last 30 days
        offset = timedelta(seconds=random.randint(0, 30*24*60*60))
        log_entry["timestamp"] = (base_time - offset).isoformat()
        
        logs.append(log_entry)
        
    print(f"Injecting {num_attacks} attack sequences...")
    # Inject attack traffic (Clusters in specific short time windows)
    for _ in range(num_attacks):
        attack = generate_attack_profile()
        target_func_name = attack["target_function"]
        # Match function by name
        func = next(f for f in FUNCTIONS if f.__name__ == target_func_name)
        
        # Attack burst happens within a specific hour
        attack_base_time = base_time - timedelta(seconds=random.randint(0, 30*24*60*60))
        
        for _ in range(attack["invocation_count"]):
            log_entry = func(attack["ip"], is_attack=True)
            # Attacks are sequential/rapid
            burst_offset = timedelta(seconds=random.randint(0, 3600))
            log_entry["timestamp"] = (attack_base_time + burst_offset).isoformat()
            
            logs.append(log_entry)

    # Sort logs randomly to simulate concurrent/sequential real-world events
    random.shuffle(logs)
    
    # Save to CSV
    # Go up one directory to the project root to save the log file
    project_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    output_path = os.path.join(project_dir, output_file)
    
    print(f"Saving {len(logs)} logs to {output_path}...")
    with open(output_path, mode="w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=["timestamp", "function_name", "execution_time", "memory_usage", "error_flag", "request_ip"])
        writer.writeheader()
        for log in logs:
            writer.writerow(log)
            
    print("Log generation complete.")

if __name__ == "__main__":
    generate_logs()
