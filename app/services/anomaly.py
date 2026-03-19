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
        "reason": "Normal behavior",
        "count": failed_count
    }