import random

# Threat Intelligence mock list of malicious IPs
MALICIOUS_IPS = [
    "192.168.1.100",  # Mock attacker IP 1
    "10.0.0.99",      # Mock attacker IP 2
    "172.16.5.50"     # Mock attacker IP 3
]

def generate_attack_profile():
    """Generates an attack configuration randomly to simulate different threat vectors."""
    attack_types = ["dos", "brute_force", "data_exfiltration"]
    selected_attack = random.choice(attack_types)
    attacker_ip = random.choice(MALICIOUS_IPS)

    if selected_attack == "dos":
        return {
            "type": "dos",
            "ip": attacker_ip,
            "target_function": "payment_processing_function",
            "invocation_count": random.randint(50, 150) # High invocation spike
        }
    elif selected_attack == "brute_force":
        return {
            "type": "brute_force",
            "ip": attacker_ip,
            "target_function": "user_login_function",
            "invocation_count": random.randint(20, 60) # Repeated logins
        }
    elif selected_attack == "data_exfiltration":
        return {
            "type": "data_exfiltration",
            "ip": attacker_ip,
            "target_function": "data_fetch_function",
            "invocation_count": random.randint(10, 30) # Heavy payloads but fewer requests than DoS
        }
