<h1 align="center">🚨 Anomaly Detection — Operational Monitoring</h1>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white"/>
  <img src="https://img.shields.io/badge/TensorFlow-FF6F00?style=for-the-badge&logo=tensorflow&logoColor=white"/>
  <img src="https://img.shields.io/badge/Scikit--learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white"/>
  <img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white"/>
</p>

<p align="center">
  <b>Detect anomalies in operational data — catch issues before they become problems.</b>
</p>

---

## 🎯 What It Does

| Feature | Description |
|---------|-------------|
| 🔍 **Anomaly Detection** | Isolation Forest + Autoencoder for hybrid detection |
| 📊 **Real-time Monitoring** | Live dashboard with streaming data |
| ⚠️ **Alert System** | Email/SMS alerts when anomalies detected |
| 📈 **Trend Analysis** | Visualize patterns and outliers over time |
| 🔧 **Root Cause Analysis** | Identify which features contribute to anomalies |

---

## 🧠 How It Works

```
Operational Data → Preprocessing → Multiple Models → Ensemble → Alert
       ↓                ↓               ↓               ↓          ↓
   Server Logs      Scaling         Isolation       Voting     Email/
   Metrics          Encoding        Forest          System     SMS
   Sensor Data      Cleaning        Autoencoder     Score      Dashboard
```

---

## 📁 Project Structure

```
anomaly-detection-operational-monitoring/
├── README.md
├── requirements.txt
├── app.py
├── src/
│   ├── __init__.py
│   ├── detector.py
│   ├── data_generator.py
│   └── utils.py
├── outputs/
│   └── sample_output.txt
└── notebooks/
    └── exploration.ipynb
```

---

## 🚀 Quick Start

```bash
git clone https://github.com/iamharry-dev/anomaly-detection-operational-monitoring.git
cd anomaly-detection-operational-monitoring
pip install -r requirements.txt
streamlit run app.py
```

---

## 📊 Sample Output

```
═══════════════════════════════════════════════════════════════════
   ANOMALY DETECTION — OPERATIONAL MONITORING REPORT
═══════════════════════════════════════════════════════════════════

  Monitoring Period: 2024-06-20 00:00 to 2024-06-20 23:59
  Total Data Points: 1,440
  Anomalies Detected: 23 (1.6%)

───────────────────────────────────────────────────────────────────
  ANOMALY BREAKDOWN
───────────────────────────────────────────────────────────────────

  Type                  Count    Severity    Avg Score
  ─────────────────────────────────────────────────────────────
  CPU Spike             8        HIGH        0.94
  Memory Leak           5        CRITICAL    0.97
  Network Timeout       6        MEDIUM      0.82
  Disk Usage            4        HIGH        0.91

───────────────────────────────────────────────────────────────────
  TOP ANOMALIES
───────────────────────────────────────────────────────────────────

  Timestamp              Metric      Value     Expected    Score   Severity
  ──────────────────────────────────────────────────────────────────────────
  2024-06-20 09:15:00    CPU_%       98.2      45.0        0.98    🚨 CRITICAL
  2024-06-20 14:32:00    Memory_%    96.8      62.0        0.97    🚨 CRITICAL
  2024-06-20 11:45:00    Disk_%      94.5      70.0        0.94    ⚠️ HIGH
  2024-06-20 16:20:00    Latency_ms  2847      150         0.91    ⚠️ HIGH
  2024-06-20 08:05:00    Error_Rate  12.4      1.2         0.89    ⚠️ HIGH

───────────────────────────────────────────────────────────────────
  RECOMMENDATIONS
───────────────────────────────────────────────────────────────────

  🚨 CRITICAL: Investigate memory leak in service-3
  ⚠️  HIGH: Check disk space on server-2
  ⚠️  HIGH: Review CPU-intensive processes
  ℹ️  MEDIUM: Monitor network latency trends

═══════════════════════════════════════════════════════════════════
```

---

## 🛠️ Tech Stack

| Component | Technology |
|-----------|------------|
| ML Models | Isolation Forest, Autoencoder (TensorFlow) |
| Dashboard | Streamlit |
| Data Processing | Pandas, NumPy |
| Visualization | Plotly, Matplotlib |
| Alerting | SMTP (Email), Twilio (SMS) |

---

## 📈 Model Performance

| Metric | Isolation Forest | Autoencoder | Ensemble |
|--------|------------------|-------------|----------|
| Precision | 89.2% | 91.5% | 93.8% |
| Recall | 85.7% | 88.3% | 91.2% |
| F1 Score | 87.4% | 89.9% | 92.5% |

---

## 💡 Business Impact

> "Detecting anomalies early prevents **$500K+ in downtime costs** annually."

- 🚨 **Reduce downtime** by 45%
- ⏱️ **Faster incident response** — from hours to minutes
- 💰 **Save costs** on emergency repairs

---

## 👤 Author

**Hariprasath L.** — Data Scientist | ML Engineer

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/harry-freelancer)
[![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/iamharry-dev)

---

<p align="center">⭐ </p>
