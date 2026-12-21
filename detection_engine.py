
import re
from urllib.parse import unquote

from database import save_alert, track_ip


ACCESS_PATTERN = r'(\S+) - - \[(.*?)\] "(.*?)" (\d+) (\d+) "(.*?)"'


def process_auth_logs(auth_logs, state):

    for log in auth_logs:
        parts = log.split()

        if len(parts) < 5:
            continue

        ip = parts[2]
        event = parts[3]

        # Track every valid IP address
        track_ip(ip)

        if event == "LOGIN_FAILED":

            state["failed_logins"][ip] = (
                state["failed_logins"].get(ip, 0) + 1
            )

            count = state["failed_logins"][ip]

            if count == 3:
                print("MEDIUM ALERT:", ip, "-", count, "failed attempts")

                save_alert(
                    ip,
                    "Brute Force",
                    "MEDIUM",
                    f"{count} failed login attempts detected"
                )

            elif count == 5:
                print("HIGH ALERT:", ip, "-", count, "failed attempts")

                save_alert(
                    ip,
                    "Brute Force",
                    "HIGH",
                    f"{count} failed login attempts detected"
                )


def process_access_logs(access_logs, state):

    sql_patterns = [
        r"union\s+select",
        r"or\s+1\s*=\s*1",
        r"drop\s+table"
    ]

    xss_patterns = [
        r"<script",
        r"javascript:",
        r"onerror\s*=",
        r"onload\s*="
    ]

    path_patterns = [
        r"\.\./",
        r"\.\.\\"
    ]

    for log in access_logs:

        match = re.search(ACCESS_PATTERN, log)

        if not match:
            continue

        ip = match.group(1)
        status_code = int(match.group(4))

        # Track every valid IP address
        track_ip(ip)

        decoded_log = unquote(log)

        # SQL Injection Detection
        for rule in sql_patterns:
            if re.search(rule, decoded_log, re.IGNORECASE):

                print("HIGH ALERT: SQL Injection from", ip)

                save_alert(
                    ip,
                    "SQL Injection",
                    "HIGH",
                    "Suspicious SQL injection pattern detected"
                )
                break

        # XSS Detection
        for rule in xss_patterns:
            if re.search(rule, decoded_log, re.IGNORECASE):

                print("HIGH ALERT: XSS attempt from", ip)

                save_alert(
                    ip,
                    "XSS",
                    "HIGH",
                    "Possible cross-site scripting attempt detected"
                )
                break

        # Path Traversal Detection
        for rule in path_patterns:
            if re.search(rule, decoded_log, re.IGNORECASE):

                print("HIGH ALERT: Path Traversal from", ip)

                save_alert(
                    ip,
                    "Path Traversal",
                    "HIGH",
                    "Suspicious directory traversal pattern detected"
                )
                break

        # HTTP Scanning Detection
        if status_code in [403, 404]:

            state["error_counts"][ip] = (
                state["error_counts"].get(ip, 0) + 1
            )

            count = state["error_counts"][ip]

            if count == 3:
                print("HIGH ALERT:", ip, "-", count, "HTTP errors")

                save_alert(
                    ip,
                    "HTTP Scanning",
                    "HIGH",
                    f"{count} HTTP 403/404 errors detected"
                )


def process_new_logs(auth_logs, access_logs, state):

    if auth_logs:
        process_auth_logs(auth_logs, state)

    if access_logs:
        process_access_logs(access_logs, state)
