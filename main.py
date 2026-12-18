import os
from cloud_module.log_generator import generate_logs
from analytics_module.data_loader import load_data
from analytics_module.preprocessing import preprocess_data
from analytics_module.feature_engineering import engineer_features
from analytics_module.anomaly_model import train_and_detect
from security_module.detection_engine import run_detection

def run_pipeline():
    print("="*50)
    print("SERVERLESS THREAT INTELLIGENCE FRAMEWORK PIPELINE")
    print("="*50)
    
    # Clean up previous runs
    if os.path.exists("alerts.log"):
        os.remove("alerts.log")
        
    print("\n[Phase 1] Cloud Simulation: Generating Logs...")
    # Simulate 1000 normal requests and 10 attack bursts
    generate_logs(num_normal_records=1000, num_attacks=10, output_file="logs.csv")
    
    print("\n[Phase 2] Analytics: Loading & Processing Logs...")
    df = load_data("logs.csv")
    df = preprocess_data(df)
    df = engineer_features(df)
    
    print("\n[Phase 3] AI Model: Anomaly Detection...")
    df_with_anomalies = train_and_detect(df, output_file="anomalies.csv")
    
    print("\n[Phase 4] Threat Intel: Correlating Signatures & Alerts...")
    final_df = run_detection(df_with_anomalies)
    
    # Save the final correlated data 
    final_df.to_csv("annotated_logs.csv", index=False)
    
    print("\n" + "="*50)
    print("PIPELINE COMPLETED SUCCESSFULLY")
    print("="*50)
    print("Check 'alerts.log' for security alarms, 'anomalies.csv' for raw model output,")
    print("and 'anomaly_visualization.png' for a data scatterplot.")
    print("Run Dashboard: py dashboard/app.py")

if __name__ == "__main__":
    run_pipeline()
