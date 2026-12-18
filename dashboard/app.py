import os
import pandas as pd
from flask import Flask, render_template, request, session, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = os.environ.get("FLASK_SECRET_KEY", "dev-only-change-this")

# Helper to get paths
def get_data_path(filename):
    # project/dashboard/app.py -> project/filename
    return os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), filename)

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")
        
        # Simple hardcoded authentication for demonstration
        if username == os.environ.get("ADMIN_USERNAME") and password == os.environ.get("ADMIN_PASSWORD"):
            session['logged_in'] = True
            session['username'] = username
            return redirect(url_for('index'))
        else:
            flash("Invalid credentials. Access denied.")
            
    return render_template("login.html")

@app.route("/logout")
def logout():
    session.pop('logged_in', None)
    session.pop('username', None)
    return redirect(url_for('login'))

@app.route("/")
def index():
    if not session.get('logged_in'):
        return redirect(url_for('login'))
    return render_template("index.html")

@app.route("/invocations")
def invocations():
    log_path = get_data_path("annotated_logs.csv")
    if os.path.exists(log_path):
        df = pd.read_csv(log_path)
        if 'timestamp' in df.columns:
            df = df.sort_values(by='timestamp', ascending=False)
        table_html = df.to_html(classes="table table-dark table-hover table-striped", index=False)
    else:
        table_html = "<p class='text-muted'>No data available. Run the pipeline first.</p>"
    return render_template("data_table.html", title="Total Invocations Evaluated", table_html=table_html)

@app.route("/anomalies")
def anomalies():
    log_path = get_data_path("annotated_logs.csv")
    if os.path.exists(log_path):
        df = pd.read_csv(log_path)
        if 'timestamp' in df.columns:
            df = df.sort_values(by='timestamp', ascending=False)
        anomalies_df = df[df['status'] == 'Anomaly']
        table_html = anomalies_df.to_html(classes="table table-dark table-hover table-striped", index=False)
    else:
        table_html = "<p class='text-muted'>No data available.</p>"
    return render_template("data_table.html", title="ML Isolation Forest Outliers", table_html=table_html)

@app.route("/blocked_ips")
def blocked_ips():
    log_path = get_data_path("annotated_logs.csv")
    if os.path.exists(log_path):
        df = pd.read_csv(log_path)
        threat_df = df[df['threat_classification'].isin(['Suspicious', 'Confirmed Attack'])]
        
        # Display unique IPs and their related statistics
        ip_summary = threat_df.groupby('request_ip').agg({
            'function_name': 'count', 
            'threat_classification': 'first'
        }).reset_index().rename(columns={'function_name': 'blocked_requests_count'})
        
        # Optionally sort by count descending
        ip_summary = ip_summary.sort_values(by='blocked_requests_count', ascending=False)
        
        table_html = ip_summary.to_html(classes="table table-dark table-hover table-striped", index=False)
    else:
        table_html = "<p class='text-muted'>No datavailable.</p>"
    return render_template("data_table.html", title="Blocked Vectors / IPs", table_html=table_html)

@app.route("/api/data")
def api_data():
    if not session.get('logged_in'):
        return {"error": "Unauthorized"}, 401
        
    timeframe = request.args.get('timeframe', '1d')
    log_path = get_data_path("annotated_logs.csv")
    alert_path = get_data_path("alerts.log")
    
    total_requests = 0
    anomalies_detected = 0
    suspicious_ips = 0
    recent_alerts = []
    
    invocations = []
    outliers = []
    blocked_ips_list = []
    
    # Process Logs if they exist
    if os.path.exists(log_path):
        df = pd.read_csv(log_path)
        
        # Apply Time Filtering
        if 'timestamp' in df.columns:
            df['timestamp'] = pd.to_datetime(df['timestamp'])
            max_ts = df['timestamp'].max()
            
            if timeframe == '1h':
                df = df[df['timestamp'] >= max_ts - pd.Timedelta(hours=1)]
            elif timeframe == '1d':
                df = df[df['timestamp'] >= max_ts - pd.Timedelta(days=1)]
            elif timeframe == '1w':
                df = df[df['timestamp'] >= max_ts - pd.Timedelta(days=7)]
            elif timeframe == '1m':
                df = df[df['timestamp'] >= max_ts - pd.Timedelta(days=30)]
                
        # Always sort desc by time
        if 'timestamp' in df.columns:
            df = df.sort_values(by='timestamp', ascending=False)
                
        total_requests = len(df)
        
        # Anomalies count and IPs
        anomalies_df = df[df['status'] == 'Anomaly']
        anomalies_detected = len(anomalies_df)
        
        # Suspicious IPs
        threat_df = df[df['threat_classification'].isin(['Suspicious', 'Confirmed Attack'])]
        suspicious_ips = threat_df['request_ip'].nunique()
        
        # Top 5 Invocations for table
        for _, row in df.head(5).iterrows():
            invocations.append({
                'function_name': row.get('function_name', ''),
                'execution_time': round(row.get('execution_time', 0), 4),
                'memory_usage': round(row.get('memory_usage', 0), 2),
                'anomaly_score': round(row.get('anomaly_score', 0), 2) if 'anomaly_score' in row else 0,
                'error_flag': int(row.get('error_flag', 0))
            })
            
        # Top 5 Outliers for table
        for _, row in anomalies_df.head(5).iterrows():
            outliers.append({
                'function_name': row.get('function_name', ''),
                'anomaly_score': round(row.get('anomaly_score', 0), 2) if 'anomaly_score' in row else 0,
                'error_flag': int(row.get('error_flag', 0))
            })
            
        # Blocked IPs summary table
        if not threat_df.empty:
            ip_summary = threat_df.groupby('request_ip').agg({
                'function_name': 'count', 
                'threat_classification': 'first'
            }).reset_index().rename(columns={'function_name': 'count'})
            ip_summary = ip_summary.sort_values(by='count', ascending=False)
            
            for _, row in ip_summary.head(5).iterrows():
                classification = row['threat_classification']
                conf = "Confirmed" if classification == "Confirmed Attack" else "High Confidence"
                blocked_ips_list.append({
                    'ip': row['request_ip'],
                    'count': row['count'],
                    'classification': classification,
                    'confidence': conf
                })

    # Read the latest alerts from log file
    if os.path.exists(alert_path):
        with open(alert_path, 'r') as f:
            lines = f.readlines()
            # Get the last 20 alerts backwards
            recent_alerts = [line.strip().replace("\033[91m", "").replace("\033[0m", "") for line in reversed(lines[-20:])]

    return {
        "total_requests": total_requests,
        "anomalies_detected": anomalies_detected,
        "suspicious_ip_count": suspicious_ips,
        "recent_alerts": recent_alerts,
        "invocations": invocations,
        "outliers": outliers,
        "blocked_ips": blocked_ips_list
    }

if __name__ == "__main__":
    # Run the dashboard securely on localhost
    app.run(debug=True, port=5000)

