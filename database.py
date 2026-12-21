
import sqlite3
from pathlib import Path
from datetime import datetime
import ipaddress

BASE_DIR = Path(__file__).resolve().parent
db_file = BASE_DIR / "sentinel.db"


def initialize_database():
    connection = sqlite3.connect(db_file)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS observed_ips (
            ip_address TEXT PRIMARY KEY,
            first_seen TEXT,
            last_seen TEXT,
            occurrences INTEGER DEFAULT 1
        )
    """)

    connection.commit()
    connection.close()


def track_ip(ip):

    try:
        ip = str(ipaddress.ip_address(ip))
    except ValueError:
        return

    connection = sqlite3.connect(db_file)
    cursor = connection.cursor()

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    cursor.execute("""
        INSERT INTO observed_ips
        (ip_address, first_seen, last_seen, occurrences)
        VALUES (?, ?, ?, 1)
        ON CONFLICT(ip_address)
        DO UPDATE SET
            last_seen = excluded.last_seen,
            occurrences = occurrences + 1
    """, (ip, timestamp, timestamp))

    connection.commit()
    connection.close()


def save_alert(source_ip, alert_type, severity, description):

    connection = sqlite3.connect(db_file)
    cursor = connection.cursor()

    cursor.execute("""
        SELECT id FROM alerts
        WHERE source_ip = ?
        AND alert_type = ?
        AND severity = ?
        AND description = ?
    """, (source_ip, alert_type, severity, description))

    existing_alert = cursor.fetchone()

    if existing_alert:
        print("Duplicate alert skipped!")
        connection.close()
        return

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    cursor.execute("""
        INSERT INTO alerts
        (timestamp, source_ip, alert_type, severity, description)
        VALUES (?, ?, ?, ?, ?)
    """, (timestamp, source_ip, alert_type, severity, description))

    connection.commit()
    connection.close()

    print("Alert saved successfully!")


initialize_database()
