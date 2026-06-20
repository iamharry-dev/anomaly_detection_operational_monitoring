import pandas as pd
from datetime import datetime

def format_anomaly_output(anomaly_row):
    return f"""
  🚨 ANOMALY DETECTED
  ─────────────────────────────────────────
  Timestamp:   {anomaly_row['timestamp']}
  Metric:      {anomaly_row['metric']}
  Value:       {anomaly_row['value']}
  Expected:    {anomaly_row['expected']}
  Score:       {anomaly_row['anomaly_score']:.4f}
  Severity:    {anomaly_row['severity']}
"""

def generate_monitoring_report(detection_results):
    anomalies = detection_results[detection_results['is_anomaly'] == 1]
    total = len(detection_results)
    n_anomalies = len(anomalies)
    
    severity_counts = anomalies['severity'].value_counts()
    
    report = f"""
═══════════════════════════════════════════════════════════════════
   ANOMALY DETECTION — OPERATIONAL MONITORING REPORT
═══════════════════════════════════════════════════════════════════

  📅 Period: {detection_results['timestamp'].min()} to {detection_results['timestamp'].max()}
  📊 Total Data Points: {total}
  🚨 Anomalies Detected: {n_anomalies} ({n_anomalies/total*100:.1f}%)

───────────────────────────────────────────────────────────────────
  SEVERITY BREAKDOWN
───────────────────────────────────────────────────────────────────

  CRITICAL:    {severity_counts.get('HIGH', 0)} anomalies
  MEDIUM:      {severity_counts.get('MEDIUM', 0)} anomalies
  LOW:         {severity_counts.get('LOW', 0)} anomalies

───────────────────────────────────────────────────────────────────
  TOP ANOMALIES (by score)
───────────────────────────────────────────────────────────────────
"""
    
    top_anomalies = anomalies.nlargest(5, 'anomaly_score')
    for _, row in top_anomalies.iterrows():
        report += f"""
  {row['timestamp']}  |  Score: {row['anomaly_score']:.4f}  |  Severity: {row['severity']}
"""
    
    report += """
═══════════════════════════════════════════════════════════════════
"""
    return report
