from sklearn.ensemble import IsolationForest
import numpy as np

def parse_log(file_path):
    logs = []

    with open(file_path, "r") as f:
        for line in f:
            parts = line.strip().split(" ")
            logs.append({
                "level": parts[2],
                "message": " ".join(parts[3:])
            })

    return logs


def detect_anomalies(logs):
    failed_count = 0

    for log in logs:
        if "Failed login" in log["message"]:
            failed_count += 1

    if failed_count >= 2:
        return {
            "anomaly": True,
            "reason": "Multiple failed login attempts",
            "count": failed_count
        }

    return {
        "anomaly": False,
        "reason": "Normal behavior"
    }


# Optional ML (simple exposure)
def simple_ml_detection():
    data = np.array([[1], [2], [1], [5]])
    model = IsolationForest(contamination=0.2)
    model.fit(data)
    return "ML model ready"