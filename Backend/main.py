# main.py
from fastapi import FastAPI, UploadFile
from preprocessing import parse_logs
from clustering import cluster_logs
from anomaly import detect_anomalies
from llmengine import generate_summary

app = FastAPI()

@app.post("/analyze/")
async def analyze(file: UploadFile):
    content = await file.read()
    logs = content.decode().split("\n")
    
    parsed = parse_logs(logs)
    clustered = cluster_logs(parsed)
    anomalies = detect_anomalies(clustered)
    
    summary = generate_summary(anomalies)
    
    return {
        "logs": anomalies,
        "summary": summary
    }
