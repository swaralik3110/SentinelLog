
from pathlib import Path
import sqlite3
import ipaddress
from datetime import datetime

from fastapi import FastAPI, Request, HTTPException
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel


app = FastAPI()

BASE_DIR = Path(__file__).resolve().parent
db_file = BASE_DIR / "sentinel.db"


# Static files
app.mount(
    "/static",
    StaticFiles(directory=str(BASE_DIR / "static")),
    name="static"
)

templates = Jinja2Templates(
    directory=str(BASE_DIR / "templates")
)


# ==========================================
# DATABASE INITIALIZATION
# ==========================================

def initialize_ip_table():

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


initialize_ip_table()


# ==========================================
# REQUEST MODEL
# ==========================================

class IPRequest(BaseModel):
    ip_address: str


# ==========================================
# DASHBOARD HOME
# ==========================================

@app.get("/")
def home(request: Request):

    connection = sqlite3.connect(db_file)
    cursor = connection.cursor()

    cursor.execute("SELECT COUNT(*) FROM alerts")
    total_alerts = cursor.fetchone()[0]

    cursor.execute(
        "SELECT COUNT(*) FROM alerts WHERE alert_type = ?",
        ("Brute Force",)
    )
    failed_logins = cursor.fetchone()[0]

    cursor.execute(
        "SELECT COUNT(DISTINCT source_ip) FROM alerts"
    )
    suspicious_ips = cursor.fetchone()[0]

    cursor.execute(
        "SELECT COUNT(*) FROM alerts WHERE severity = ?",
        ("HIGH",)
    )
    high_alerts = cursor.fetchone()[0]

    cursor.execute("""
        SELECT timestamp, source_ip, alert_type,
               severity, description
        FROM alerts
        ORDER BY id DESC
        LIMIT 10
    """)
    recent_alerts = cursor.fetchall()

    cursor.execute("""
        SELECT severity, COUNT(*)
        FROM alerts
        GROUP BY severity
    """)
    severity_data = cursor.fetchall()

    cursor.execute("""
        SELECT alert_type, COUNT(*)
        FROM alerts
        GROUP BY alert_type
    """)
    threat_data = cursor.fetchall()

    # Retrieve all observed IP addresses
    cursor.execute("""
        SELECT
            o.ip_address,
            o.first_seen,
            o.last_seen,
            o.occurrences,
            CASE
                WHEN EXISTS (
                    SELECT 1 FROM alerts a
                    WHERE a.source_ip = o.ip_address
                )
                THEN 'Suspicious'
                ELSE 'Normal'
            END AS status
        FROM observed_ips o
        ORDER BY o.last_seen DESC
    """)

    observed_ips = cursor.fetchall()
    total_ips = len(observed_ips)

    cursor.execute("SELECT MAX(id) FROM alerts")
    latest_alert_id = cursor.fetchone()[0] or 0

    connection.close()

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "total_alerts": total_alerts,
            "failed_logins": failed_logins,
            "suspicious_ips": suspicious_ips,
            "high_alerts": high_alerts,
            "recent_alerts": recent_alerts,
            "severity_data": severity_data,
            "threat_data": threat_data,
            "latest_alert_id": latest_alert_id,
            "observed_ips": observed_ips,
            "total_ips": total_ips
        }
    )


# ==========================================
# NEW ALERTS API
# ==========================================

@app.get("/api/alerts")
def get_new_alerts(after_id: int = 0):

    connection = sqlite3.connect(db_file)
    cursor = connection.cursor()

    cursor.execute("""
        SELECT id, timestamp, source_ip,
               alert_type, severity, description
        FROM alerts
        WHERE id > ?
        ORDER BY id ASC
        LIMIT 50
    """, (after_id,))

    rows = cursor.fetchall()
    connection.close()

    alerts = []

    for row in rows:
        alerts.append({
            "id": row[0],
            "timestamp": row[1],
            "source_ip": row[2],
            "alert_type": row[3],
            "severity": row[4],
            "description": row[5]
        })

    return {"alerts": alerts}


# ==========================================
# OBSERVED IP ADDRESSES API
# ==========================================

@app.get("/api/ips")
def get_observed_ips(search: str = ""):

    connection = sqlite3.connect(db_file)
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            o.ip_address,
            o.first_seen,
            o.last_seen,
            o.occurrences,
            CASE
                WHEN EXISTS (
                    SELECT 1 FROM alerts a
                    WHERE a.source_ip = o.ip_address
                )
                THEN 'Suspicious'
                ELSE 'Normal'
            END AS status
        FROM observed_ips o
        WHERE o.ip_address LIKE ?
        ORDER BY o.last_seen DESC
    """, (f"%{search}%",))

    rows = cursor.fetchall()
    connection.close()

    ips = []

    for row in rows:
        ips.append({
            "ip_address": row[0],
            "first_seen": row[1],
            "last_seen": row[2],
            "occurrences": row[3],
            "status": row[4]
        })

    return {
        "total_ips": len(ips),
        "ips": ips
    }


# ==========================================
# ADD IP ADDRESS API
# ==========================================

@app.post("/api/add-ip")
def add_ip(request: IPRequest):

    # Validate IP address
    try:
        ip = str(
            ipaddress.ip_address(request.ip_address.strip())
        )

    except ValueError:
        raise HTTPException(
            status_code=400,
            detail="Invalid IP address"
        )

    # Log file paths
    auth_file = BASE_DIR / "sample_logs" / "auth.log"
    access_file = BASE_DIR / "sample_logs" / "access.log"

    # Generate timestamps
    now = datetime.now()

    auth_timestamp = now.strftime("%Y-%m-%d %H:%M:%S")
    access_timestamp = now.strftime("%d/%b/%Y:%H:%M:%S %z")

    # Create simulated normal log entries
    # Five fields are required by the current auth log parser.
    auth_entry = (
        f"{auth_timestamp} {ip} LOGIN_SUCCESS user\n"
    )

    access_entry = (
        f'{ip} - - [{access_timestamp}] '
        f'"GET /home HTTP/1.1" 200 123 "-" "SentinelLog"\n'
    )

    # Append entries to both log files
    try:

        with open(auth_file, "a", encoding="utf-8") as file:
            file.write(auth_entry)

        with open(access_file, "a", encoding="utf-8") as file:
            file.write(access_entry)

    except OSError as error:

        raise HTTPException(
            status_code=500,
            detail=f"Could not write log entries: {error}"
        )

    return {
        "message": "IP added successfully",
        "ip_address": ip,
        "files_updated": [
            "auth.log",
            "access.log"
        ]
    }
