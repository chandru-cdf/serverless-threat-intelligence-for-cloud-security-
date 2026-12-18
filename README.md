# 🛡️ Serverless Threat Intelligence for Cloud Security

An intelligent cloud security monitoring system designed to detect anomalies, identify suspicious activities, classify potential cyber threats, and visualize security insights through an interactive dashboard.

## 📌 Project Overview

Serverless Threat Intelligence for Cloud Security is a Python-based security monitoring solution that analyzes serverless function execution logs to identify abnormal behavior and potential security threats.

The system uses machine learning-based anomaly detection, log analysis, and threat classification techniques to monitor serverless activities. It also provides an interactive web dashboard where users can explore execution statistics, detected anomalies, suspicious IP addresses, and security alerts.

## 🎯 Objectives

- Monitor serverless function activities and execution logs.
- Detect abnormal behavior using machine learning techniques.
- Identify suspicious IP addresses and potential cyber threats.
- Analyze execution time, memory usage, request frequency, and error rates.
- Generate security alerts for detected threats.
- Visualize security insights through an interactive dashboard.

## ✨ Key Features

- **Log Generation:** Generates serverless function execution logs for security analysis.
- **Data Preprocessing:** Cleans and prepares log data for analysis.
- **Feature Engineering:** Extracts relevant features from execution logs.
- **Anomaly Detection:** Uses an Isolation Forest-based approach to identify unusual activities.
- **Threat Intelligence:** Classifies suspicious activities and potential threats.
- **Security Alerts:** Generates alerts based on detected threats.
- **Interactive Dashboard:** Displays security metrics, anomalies, alerts, and suspicious IP information.
- **Data Visualization:** Presents analyzed security data in an easy-to-understand format.

## 🏗️ Project Architecture

The project is organized into separate modules for better maintainability and functionality.

```text
Serverless-Threat-Intelligence/
│
├── analytics_module/
│   ├── anomaly_model.py
│   ├── data_loader.py
│   ├── feature_engineering.py
│   └── preprocessing.py
│
├── cloud_module/
│   ├── attack_simulator.py
│   ├── log_generator.py
│   └── serverless_functions.py
│
├── dashboard/
│   ├── app.py
│   ├── static/
│   └── templates/
│
├── security_module/
│   ├── alert_system.py
│   ├── detection_engine.py
│   └── threat_intelligence.py
│
├── annotated_logs.csv
├── anomalies.csv
├── logs.csv
├── anomaly_visualization.png
├── main.py
├── requirements.txt
├── run_dashboard.bat
├── run_pipeline.bat
│
├── algorithm_presentation.pdf
├── implementation_presentation.pdf
├── simplified_module_slides.pdf
└── project_report.pdf
```

## ⚙️ Technologies Used

- **Programming Language:** Python
- **Web Framework:** Flask
- **Data Processing:** Pandas
- **Machine Learning:** Scikit-learn / Isolation Forest
- **Data Visualization:** Matplotlib
- **Frontend:** HTML, CSS, JavaScript
- **Development Environment:** Visual Studio Code

## 🔄 How It Works

1. **Log Generation:** Serverless function activities are simulated and execution logs are generated.
2. **Data Collection:** Generated logs are collected for further analysis.
3. **Preprocessing:** Raw log data is cleaned and transformed.
4. **Feature Engineering:** Important features such as execution time, memory
