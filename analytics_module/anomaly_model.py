import pandas as pd
import numpy as np
import os
from sklearn.ensemble import IsolationForest
import matplotlib.pyplot as plt

def train_and_detect(df, output_file="anomalies.csv"):
    """
    Trains Isolation Forest on the extracted features,
    scores the records, and flags anomalies.
    """
    print("Training anomaly detection model (Isolation Forest)...")
    
    # Select features for our model
    features_to_use = [
        'norm_execution_time', 
        'norm_memory_usage', 
        'request_frequency', 
        'error_rate', 
        'average_execution_time'
    ]
    
    # Initialize the model
    # contamination defines the proportion of outliers in the data set
    model = IsolationForest(contamination=0.05, random_state=42)
    
    X = df[features_to_use]
    
    # Fit the model and predict (-1 for anomalies, 1 for normal)
    df['anomaly_label'] = model.fit_predict(X)
    
    # Decision function returns average anomaly score of the base classifiers
    # The lower, the more abnormal
    df['anomaly_score'] = model.decision_function(X)
    
    # Remap label from (-1, 1) to (Anomaly, Normal)
    df['status'] = df['anomaly_label'].apply(lambda x: 'Anomaly' if x == -1 else 'Normal')
    
    print(df['status'].value_counts())
    
    # Filter and save the anomalies
    anomalies_df = df[df['status'] == 'Anomaly']
    
    project_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    output_path = os.path.join(project_dir, output_file)
    
    print(f"Saving {len(anomalies_df)} anomalies to {output_path}...")
    anomalies_df.to_csv(output_path, index=False)
    
    visualize_anomalies(df)
    
    return df

def visualize_anomalies(df):
    """
    Scatter plotting of anomalies vs normal traffic.
    """
    # Create the scatter plot
    plt.figure(figsize=(10, 6))

    normal = df[df['status'] == 'Normal']
    anomalies = df[df['status'] == 'Anomaly']
    
    plt.scatter(normal['request_frequency'], normal['norm_memory_usage'], 
                alpha=0.6, color='blue', label='Normal', s=10)
    
    plt.scatter(anomalies['request_frequency'], anomalies['norm_memory_usage'], 
                alpha=0.8, color='red', label='Anomaly', s=25, edgecolors='black')
                
    plt.title('Anomaly Detection: Request Frequency vs Memory Usage')
    plt.xlabel('Request Frequency (by IP)')
    plt.ylabel('Normalized Memory Usage')
    plt.legend()
    plt.grid(True, linestyle='--', alpha=0.5)
    
    project_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    plot_path = os.path.join(project_dir, "anomaly_visualization.png")
    
    plt.savefig(plot_path)
    print(f"Visualization saved to {plot_path}")
    
    # Important: Do not block execution by showing the plot in a serverless/headless environment
    # plt.show()
