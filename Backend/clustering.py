# clustering.py
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.cluster import KMeans

def cluster_logs(logs, k=3):
    messages = [log["message"] for log in logs]
    
    vectorizer = TfidfVectorizer()
    X = vectorizer.fit_transform(messages)
    
    model = KMeans(n_clusters=k)
    labels = model.fit_predict(X)
    
    for i, log in enumerate(logs):
        log["cluster"] = int(labels[i])
    
    return logs
