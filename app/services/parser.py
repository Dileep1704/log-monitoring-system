def parse_log(file_path):
    logs = []

    with open(file_path, "r") as f:
        for line in f:
            parts = line.strip().split(" ")

            if len(parts) < 3:
                continue

            logs.append({
                "level": parts[1],
                "message": " ".join(parts[2:])
            })

    return logs