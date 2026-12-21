
from pathlib import Path
import re

BASE_DIR = Path(__file__).parent
access_file = BASE_DIR / "sample_logs" / "access.log"

with open(access_file, "r") as file:
    access_logs = file.readlines()

parsed_access_logs = []

pattern = r'(\S+) - - \[(.*?)\] "(.*?)" (\d+) (\d+) "(.*?)"'

for log in access_logs:
    match = re.search(pattern, log)

    if not match:
        continue

    request_parts = match.group(3).split()

    if len(request_parts) != 3:
        continue

    log_entry = {
        "ip_address": match.group(1),
        "timestamp": match.group(2),
        "method": request_parts[0],
        "url": request_parts[1],
        "status_code": int(match.group(4)),
        "response_size": int(match.group(5)),
        "user_agent": match.group(6)
    }

    parsed_access_logs.append(log_entry)

for entry in parsed_access_logs:
    print(entry)
