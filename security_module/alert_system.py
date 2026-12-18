import os
import datetime

def generate_alert(alert_data, output_file="alerts.log"):
    """
    Logs an alert to the console and appends it to alerts.log.
    """
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    alert_message = (
        f"[{timestamp}] ALERT | "
        f"Severity: {alert_data.get('severity_level', 'UNKNOWN')} | "
        f"Type: {alert_data.get('attack_type', 'Suspicious Activity')} | "
        f"IP: {alert_data.get('request_ip', 'N/A')} | "
        f"Function: {alert_data.get('function_name', 'N/A')} | "
        f"Anomaly Score: {alert_data.get('anomaly_score', 0):.4f}"
    )

    # Print to console
    print(f"\033[91m{alert_message}\033[0m")  # Red text in terminal
    
    # Save to file
    project_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    file_path = os.path.join(project_dir, output_file)
    
    with open(file_path, "a") as f:
        f.write(alert_message + "\n")
