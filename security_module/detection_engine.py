from .threat_intelligence import check_ip_reputation, THRESHOLDS
from .alert_system import generate_alert

def evaluate_threat(row):
    """
    Evaluates individual serverless log records for potential threats
    using correlation logic combining ML and Known Signatures.
    Classifications: Normal, Suspicious, Confirmed Attack
    """
    is_anomaly_by_ml = row.get("status") == "Anomaly"
    request_ip = row.get("request_ip")
    known_actor = check_ip_reputation(request_ip)
    
    classification = "Normal"
    severity = "INFO"
    attack_type = "None"
    
    # Check 1: Known Threat Intelligence match
    if known_actor:
        classification = "Confirmed Attack"
        severity = "HIGH"
        attack_type = f"Known Threat Actor: {known_actor}"
    
    # Check 2: Behavior Thresholds exceeded
    elif (row.get('request_frequency', 0) > THRESHOLDS['max_request_frequency_per_ip'] or 
          row.get('error_rate', 0.0) > THRESHOLDS['max_error_rate_per_ip']):
        classification = "Suspicious"
        severity = "MEDIUM"
        attack_type = "Threshold Exceeded"
        
        if is_anomaly_by_ml:
            classification = "Confirmed Attack"
            severity = "HIGH"
            attack_type += " + ML Anomaly"
            
    # Check 3: Just ML Anomaly detected (Zero day / unknown actor)
    elif is_anomaly_by_ml:
        classification = "Suspicious"
        severity = "LOW"
        attack_type = "AI Detected Anomaly"
        
    return classification, severity, attack_type

def run_detection(df):
    """
    Iterates over the dataset and triggers alerts for suspicious or confirmed attacks.
    """
    print("Running detection engine on annotated logs...")
    
    # We will compute threats and save them to a new column for dashboarding
    classifications = []
    
    for _, row in df.iterrows():
        classification, severity, attack_type = evaluate_threat(row)
        classifications.append(classification)
        
        if classification in ["Suspicious", "Confirmed Attack"]:
            # Format row data for alert
            alert_data = {
                "severity_level": severity,
                "attack_type": attack_type,
                "request_ip": row.get("request_ip"),
                "function_name": row.get("function_name"),
                "anomaly_score": row.get("anomaly_score", 0.0)
            }
            generate_alert(alert_data)
            
    df['threat_classification'] = classifications
    print(f"Detection engine completed. Found {classifications.count('Confirmed Attack')} Confirmed Attacks and {classifications.count('Suspicious')} Suspicious activities.")
    
    return df
