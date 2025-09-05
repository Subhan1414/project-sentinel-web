# app/ml_detector.py
import numpy as np
from sklearn.ensemble import IsolationForest
from collections import deque
import json

class AnomalyDetector:
    def __init__(self):
        self.model = IsolationForest(contamination=0.1, random_state=42)
        self.training_data = deque(maxlen=1000)
        self.is_trained = False
        
    def add_training_data(self, metrics):
        """Add normal behavior data for training"""
        self.training_data.append(metrics)
        if len(self.training_data) >= 100 and not self.is_trained:
            self.train_model()
            
    def train_model(self):
        """Train the anomaly detection model"""
        if len(self.training_data) >= 100:
            X = np.array(list(self.training_data))
            self.model.fit(X)
            self.is_trained = True
            return True
        return False
    
    def detect_anomaly(self, current_metrics):
        """Detect if current metrics are anomalous"""
        if not self.is_trained:
            return False, 0.0
            
        prediction = self.model.predict([current_metrics])
        score = self.model.decision_function([current_metrics])[0]
        
        # Convert to probability-like score (0-1 where 1 is most anomalous)
        anomaly_score = 1 / (1 + np.exp(-score))
        
        return prediction[0] == -1, float(anomaly_score)

# Global detector instance
network_detector = AnomalyDetector()
cpu_detector = AnomalyDetector()