import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from src.data_generator import generate_operational_data
from src.detector import AnomalyDetector
from src.utils import generate_monitoring_report

st.set_page_config(page_title="Anomaly Detection Dashboard", layout="wide")

st.title("🚨 Anomaly Detection — Operational Monitoring")
st.markdown("*Catch issues before they become problems*")

@st.cache_data
def load_data():
    return generate_operational_data(1440)

@st.cache_resource
def train_detector():
    df = load_data()
    detector = AnomalyDetector(contamination=0.02)
    metrics = detector.train(df)
    return detector, metrics

df = load_data()
detector, metrics = train_detector()

col1, col2, col3, col4 = st.columns(4)
col1.metric("Data Points", f"{metrics['total_points']:,}")
col2.metric("Anomalies", f"{metrics['anomalies_detected']}")
col3.metric("Anomaly Rate", f"{metrics['anomaly_rate']:.1f}%")
col4.metric("F1 Score", f"{metrics.get('f1', 0):.3f}")

st.divider()

results = detector.detect(df)

st.subheader("📊 Metric Overview")
metrics_to_plot = ['cpu_percent', 'memory_percent', 'disk_percent', 'network_latency_ms']
selected_metrics = st.multiselect("Select Metrics", metrics_to_plot, default=metrics_to_plot[:2])

fig = go.Figure()
for metric in selected_metrics:
    fig.add_trace(go.Scatter(
        x=results['timestamp'], y=results[metric],
        name=metric, mode='lines'
    ))

anomalies = results[results['is_anomaly'] == 1]
for metric in selected_metrics:
    fig.add_trace(go.Scatter(
        x=anomalies['timestamp'], y=anomalies[metric],
        mode='markers', name=f'{metric} (anomaly)',
        marker=dict(size=8, color='red', symbol='x')
    ))

fig.update_layout(height=400, margin=dict(l=0, r=0, t=30, b=0))
st.plotly_chart(fig, use_container_width=True)

st.divider()

col_left, col_right = st.columns(2)

with col_left:
    st.subheader("🎯 Anomaly Score Distribution")
    fig = px.histogram(results, x='anomaly_score', color='is_anomaly',
                       nbins=50, color_discrete_sequence=['#00CC96', '#EF553B'])
    st.plotly_chart(fig, use_container_width=True)

with col_right:
    st.subheader("⚠️ Severity Breakdown")
    severity_counts = anomalies['severity'].value_counts()
    fig = px.pie(values=severity_counts.values, names=severity_counts.index,
                 color_discrete_sequence=['#EF553B', '#FFA15A', '#FECB52'])
    st.plotly_chart(fig, use_container_width=True)

st.divider()

st.subheader("📈 Feature Importance")
importance = detector.get_feature_importance(df)
importance_df = pd.DataFrame({'Feature': importance.keys(), 'Importance': importance.values()})
fig = px.bar(importance_df, x='Importance', y='Feature', orientation='h',
             color='Importance', color_continuous_scale='Reds')
st.plotly_chart(fig, use_container_width=True)

st.divider()

report = generate_monitoring_report(results)
st.code(report, language=None)
