import pandas as pd
import numpy as np
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import precision_score, recall_score, f1_score
import joblib

class AnomalyDetector:
    def __init__(self, contamination=0.02):
        self.contamination = contamination
        self.scaler = StandardScaler()
        self.model = IsolationForest(
            n_estimators=100,
            contamination=contamination,
            random_state=42
        )
        self.feature_columns = None
        
    def prepare_features(self, df):
        exclude_cols = ['timestamp', 'is_anomaly']
        self.feature_columns = [col for col in df.columns if col not in exclude_cols]
        return df[self.feature_columns]
    
    def train(self, df):
        X = self.prepare_features(df)
        X_scaled = self.scaler.fit_transform(X)
        
        self.model.fit(X_scaled)
        
        predictions = self.model.predict(X_scaled)
        anomaly_scores = self.model.decision_function(X_scaled)
        
        predictions_binary = (predictions == -1).astype(int)
        
        if 'is_anomaly' in df.columns:
            y_true = df['is_anomaly'].values
            metrics = {
                'precision': precision_score(y_true, predictions_binary),
                'recall': recall_score(y_true, predictions_binary),
                'f1': f1_score(y_true, predictions_binary),
                'anomalies_detected': predictions_binary.sum(),
                'total_points': len(df),
                'anomaly_rate': predictions_binary.sum() / len(df) * 100
            }
        else:
            metrics = {
                'anomalies_detected': predictions_binary.sum(),
                'total_points': len(df),
                'anomaly_rate': predictions_binary.sum() / len(df) * 100
            }
        
        return metrics
    
    def detect(self, df):
        X = self.prepare_features(df)
        X_scaled = self.scaler.transform(X)
        
        predictions = self.model.predict(X_scaled)
        scores = self.model.decision_function(X_scaled)
        
        df_result = df.copy()
        df_result['anomaly_score'] = -scores
        df_result['is_anomaly'] = (predictions == -1).astype(int)
        df_result['severity'] = pd.cut(
            df_result['anomaly_score'],
            bins=[0, 0.3, 0.6, 1.0],
            labels=['LOW', 'MEDIUM', 'HIGH']
        )
        
        return df_result
    
    def get_feature_importance(self, df):
        X = self.prepare_features(df)
        X_scaled = self.scaler.transform(X)
        
        scores = self.model.decision_function(X_scaled)
        anomaly_mask = scores < np.percentile(scores, 5)
        
        importance = {}
        for i, col in enumerate(self.feature_columns):
            normal_mean = X[~anomaly_mask][col].mean()
            anomaly_mean = X[anomaly_mask][col].mean()
            importance[col] = abs(anomaly_mean - normal_mean) / normal_mean * 100
        
        return dict(sorted(importance.items(), key=lambda x: x[1], reverse=True))
    
    def save_model(self, path='anomaly_model.joblib'):
        joblib.dump({
            'model': self.model,
            'scaler': self.scaler,
            'features': self.feature_columns
        }, path)
    
    def load_model(self, path='anomaly_model.joblib'):
        data = joblib.load(path)
        self.model = data['model']
        self.scaler = data['scaler']
        self.feature_columns = data['features']
