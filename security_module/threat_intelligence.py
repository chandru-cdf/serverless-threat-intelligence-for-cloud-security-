# Simulated Threat Intelligence Database

KNOWN_MALICIOUS_IPS = {
    "192.168.1.100": "Known DoS Actor",
    "10.0.0.99": "Botnet Node",
    "172.16.5.50": "Data Exfiltration Syndicate"
}

# Suspicious Behavior Thresholds
# If an IP exceeds these rates, they might be flagged even without an AI anomaly score
THRESHOLDS = {
    "max_request_frequency_per_ip": 100,  # e.g. DoS 
    "max_error_rate_per_ip": 0.7,         # e.g. Brute Force or Application scanning
    "max_execution_time_avg": 3.0         # exfiltration or resource exhaustion
}

def check_ip_reputation(ip_address):
    """
    Checks if an IP is in the known malicious list.
    Returns the threat actor description if found, else None.
    """
    return KNOWN_MALICIOUS_IPS.get(ip_address, None)
