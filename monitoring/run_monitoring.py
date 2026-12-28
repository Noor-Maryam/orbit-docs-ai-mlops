
import os
import sys
import csv
import json
import time
import uuid
import numpy as np
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

os.environ["ORBIT_VERSION"] = "1.1.0"

from fastapi.testclient import TestClient
from app.main import app
from app.model import classify_topic

client = TestClient(app)

# 30 simulated API requests: 27 valid and 3 invalid
questions = [
    "How do I reset my password?",
    "I forgot my password",
    "How can I change my password?",
    "I cannot sign in to my account",
    "I have an account access problem",
    "My WiFi is not working",
    "How do I fix WiFi?",
    "My wireless connection is down",
    "I have an internet connection problem",
    "My printer is not working",
    "How do I connect my printer?",
    "My printing device has a problem",
    "The printer is not printing",
    "How can I stay secure online?",
    "I received a phishing email",
    "I got a suspicious email",
    "How do I protect my account?",
    "How do I install software?",
    "I need to install a new application",
    "My password has expired",
    "The wireless network is unavailable",
    "My printing device stopped working",
    "I received a suspicious message",
    "How can I protect my account?",
    "I need a new app installed",
    "Please help with login access",
    "My internet connection is down",
    "ab",
    "x",
    "?"
]

records = []

for question in questions:
    request_id = str(uuid.uuid4())
    start = time.perf_counter()

    response = client.post("/ask", json={"question": question})

    latency = round((time.perf_counter() - start) * 1000, 2)

    if response.status_code == 200:
        body = response.json()
        request_id = body["request_id"]
        version = body["version"]
        status = "success"
    else:
        version = "1.1.0"
        status = "error"

    records.append({
        "request_id": request_id,
        "version": version,
        "status": status,
        "http_status": response.status_code,
        "latency_ms": latency
    })

# Save monitoring logs
log_path = ROOT / "monitoring" / "requests.jsonl"
with log_path.open("w", encoding="utf-8") as f:
    for record in records:
        f.write(json.dumps(record) + "\n")

# Calculate monitoring metrics
latencies = [r["latency_ms"] for r in records]
errors = sum(r["status"] == "error" for r in records)

error_rate = errors / len(records)
p95_latency = float(np.percentile(latencies, 95))

error_alert = error_rate > 0.05
latency_alert = p95_latency > 500

# Simulate input drift with unfamiliar questions
drift_questions = [
    "How do I book a flight?",
    "Tell me about weather forecasts",
    "What is the stock market today?",
    "How do I cook pasta?",
    "Where can I buy groceries?",
    "Explain the history of ancient Rome",
    "How do I train for a marathon?",
    "What is the capital of Japan?",
    "Give me movie recommendations",
    "How do plants grow?"
]

drift_unknown = sum(
    classify_topic(q, "1.1.0") is None
    for q in drift_questions
)

drift_rate = drift_unknown / len(drift_questions)
drift_alert = drift_rate > 0.30

report = {
    "model_version": "1.1.0",
    "total_requests": len(records),
    "error_count": errors,
    "error_rate": round(error_rate, 4),
    "p95_latency_ms": round(p95_latency, 2),
    "error_alert": error_alert,
    "latency_alert": latency_alert,
    "drift_test_cases": len(drift_questions),
    "unknown_input_count": drift_unknown,
    "input_drift_rate": round(drift_rate, 4),
    "drift_alert": drift_alert
}

with (ROOT / "reports" / "monitoring_report.json").open("w") as f:
    json.dump(report, f, indent=4)

print("MONITORING REPORT")
print(json.dumps(report, indent=4))
print("\nRequest logs saved:", log_path)
print("Monitoring report saved: reports/monitoring_report.json")
