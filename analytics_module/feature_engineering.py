import pandas as pd

def engineer_features(df):
    """
    Computes derived features for the anomaly detection model.
    - request_frequency
    - error_rate
    - average_execution_time
    """
    print("Engineering features...")
    
    # Calculate IP-level aggregates
    ip_stats = df.groupby('request_ip').agg(
        request_frequency=pd.NamedAgg(column='function_name', aggfunc='count'),
        error_rate=pd.NamedAgg(column='error_flag', aggfunc='mean'),
        average_execution_time=pd.NamedAgg(column='execution_time', aggfunc='mean')
    ).reset_index()
    
    # Merge these new features back into the main DataFrame
    # Note: These features are useful context for the Isolation Forest
    df = df.merge(ip_stats, on='request_ip', how='left')
    
    # Compute relative features if desired, but request_frequency, error_rate,
    # and average_execution_time are already mapped back per request now.
    
    print("Feature engineering complete.")
    return df
