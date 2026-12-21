
from pathlib import Path

# Get the project folder location
BASE_DIR = Path(__file__).parent

# Get the log file paths
auth_file = BASE_DIR / "sample_logs" / "auth.log"
access_file = BASE_DIR / "sample_logs" / "access.log"

# Read authentication logs
with open(auth_file, "r") as file:
    auth_logs = file.readlines()

# Read web server logs
with open(access_file, "r") as file:
    access_logs = file.readlines()

# Display the logs
print("AUTHENTICATION LOGS")
for log in auth_logs:
    print(log.strip())

print("\nWEB SERVER LOGS")
for log in access_logs:
    print(log.strip())
