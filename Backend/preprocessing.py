# preprocessing.py
import re

def parse_logs(logs):
    structured_logs = []
    
    for log in logs:
        parsed = {
            "ip": re.findall(r'\d+\.\d+\.\d+\.\d+', log),
            "status": "failed" if "failed" in log.lower() else "success",
            "message": log
        }
        structured_logs.append(parsed)
    
    return structured_logs
