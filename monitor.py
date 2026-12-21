
from pathlib import Path
import time

from detection_engine import process_new_logs


BASE_DIR = Path(__file__).resolve().parent

auth_file = BASE_DIR / "sample_logs" / "auth.log"
access_file = BASE_DIR / "sample_logs" / "access.log"


# Remember how much of each file has already been read
file_positions = {
    auth_file: auth_file.stat().st_size,
    access_file: access_file.stat().st_size
}


# Keep detection counts during monitoring
state = {
    "failed_logins": {},
    "error_counts": {}
}


def read_new_logs(file_path):

    previous_position = file_positions[file_path]

    if not file_path.exists():
        return []

    current_size = file_path.stat().st_size

    # Handle a log file being cleared or recreated
    if current_size < previous_position:
        previous_position = 0

    with open(file_path, "r", encoding="utf-8", errors="replace") as file:

        file.seek(previous_position)

        new_lines = file.readlines()

        file_positions[file_path] = file.tell()

    return new_lines


def start_monitoring():

    print("\n================================")
    print("       SENTINELLOG MONITOR")
    print("================================")

    print("Monitoring started...")
    print("Checking logs every 5 seconds.")
    print("Press CTRL + C to stop.")
    print("--------------------------------")

    try:

        while True:

            new_auth_logs = read_new_logs(auth_file)
            new_access_logs = read_new_logs(access_file)

            if new_auth_logs or new_access_logs:

                print("\nNew log entries detected!")

                process_new_logs(
                    new_auth_logs,
                    new_access_logs,
                    state
                )

                print("Log processing completed.")

            time.sleep(5)

    except KeyboardInterrupt:

        print("\nMonitoring stopped by user.")


if __name__ == "__main__":
    start_monitoring()
