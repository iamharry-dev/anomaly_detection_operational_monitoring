import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def generate_operational_data(n_points=1440):
    np.random.seed(42)
    
    timestamps = [datetime(2026, 6, 20) + timedelta(minutes=i) for i in range(n_points)]
    
    data = {
        'timestamp': timestamps,
        'cpu_percent': np.random.normal(45, 10, n_points).clip(10, 100),
        'memory_percent': np.random.normal(62, 8, n_points).clip(30, 100),
        'disk_percent': np.random.normal(70, 5, n_points).clip(40, 100),
        'network_latency_ms': np.random.normal(150, 30, n_points).clip(50, 500),
        'error_rate': np.random.normal(1.2, 0.5, n_points).clip(0, 5),
        'request_count': np.random.normal(1000, 200, n_points).clip(200, 2000)
    }
    
    df = pd.DataFrame(data)
    
    anomaly_indices = np.random.choice(n_points, 23, replace=False)
    
    for idx in anomaly_indices[:8]:
        df.loc[idx, 'cpu_percent'] = np.random.uniform(90, 99)
    
    for idx in anomaly_indices[8:13]:
        df.loc[idx, 'memory_percent'] = np.random.uniform(92, 98)
    
    for idx in anomaly_indices[13:19]:
        df.loc[idx, 'network_latency_ms'] = np.random.uniform(2000, 5000)
    
    for idx in anomaly_indices[19:]:
        df.loc[idx, 'disk_percent'] = np.random.uniform(92, 99)
    
    df['is_anomaly'] = 0
    df.loc[anomaly_indices, 'is_anomaly'] = 1
    
    return df
