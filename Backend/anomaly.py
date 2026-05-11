# anomaly.py
from sklearn.ensemble import IsolationForest

def detect_anomalies(logs):
    features = [[len(log["message"])] for log in logs]
    
    model = IsolationForest(contamination=0.1)
    preds = model.fit_predict(features)
    
    for i, log in enumerate(logs):
        log["anomaly"] = True if preds[i] == -1 else False
    
    return logs
