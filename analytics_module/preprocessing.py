from sklearn.preprocessing import StandardScaler

def preprocess_data(df):
    """
    Cleans and normalizes the log data.
    - Handles missing values
    - Removes duplicates
    - Normalizes numeric features
    """
    print("Preprocessing data...")
    
    # 1. Handle missing values
    original_len = len(df)
    df = df.dropna()
    dropped_missing = original_len - len(df)
    if dropped_missing > 0:
        print(f"Dropped {dropped_missing} rows with missing values.")

    # 2. Remove duplicates
    original_len = len(df)
    df = df.drop_duplicates()
    dropped_dupes = original_len - len(df)
    if dropped_dupes > 0:
        print(f"Dropped {dropped_dupes} duplicate rows.")

    # 3. Normalize numeric features
    scaler = StandardScaler()
    numeric_features = ['execution_time', 'memory_usage']
    
    # Keep the original features for readability in final anomaly file if needed,
    # but add normalized versions for the model
    df[['norm_execution_time', 'norm_memory_usage']] = scaler.fit_transform(df[numeric_features])
    
    print("Pre-processing complete.")
    return df
