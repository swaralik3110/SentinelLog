
from pathlib import Path

BASE_DIR = Path(__file__).parent
auth_file = BASE_DIR / "sample_logs" / "auth.log"

with open(auth_file, "r") as file:
    auth_logs = file.readlines()

parsed_logs = []

for log in auth_logs:
    parts = log.split()

    if len(parts) == 0:
        continue

    log_entry = {
        "date": parts[0],
        "time": parts[1],
        "ip_address": parts[2],
        "event": parts[3],
        "username": parts[4]
    }

    parsed_logs.append(log_entry)

for entry in parsed_logs:
    print(entry)
