# llm_engine.py
import openai

def generate_summary(logs):
    prompt = f"""
    You are a cybersecurity analyst.

    Analyze the following logs:
    {logs}

    Provide output in JSON format:
    {{
      "incident": "",
      "severity": "",
      "summary": "",
      "anomalies": [],
      "recommended_actions": []
    }}
    """

    response = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[{"role": "user", "content": prompt}]
    )

    return response['choices'][0]['message']['content']
