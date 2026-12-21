# SentinelLog — Mini SIEM & Log Threat Analyzer

SentinelLog is a Python-based Mini Security Information and Event Management (SIEM) system designed to monitor log files, identify suspicious activities, generate security alerts, and visualize security events through an interactive web dashboard.

The project uses rule-based detection techniques to identify common web and authentication-related security threats.

## Features

- **Automated Log Monitoring:** Monitors authentication and access log files for newly added entries every 5 seconds.
- **Brute Force Detection:** Identifies repeated failed login attempts.
- **SQL Injection Detection:** Detects suspicious SQL query patterns.
- **Cross-Site Scripting (XSS) Detection:** Identifies potentially malicious script patterns.
- **Path Traversal Detection:** Detects suspicious directory traversal patterns.
- **HTTP Scanning Detection:** Identifies repeated HTTP 403 and 404 errors.
- **Alert Severity Classification:** Classifies detected security events as MEDIUM or HIGH.
- **IP Monitoring:** Tracks observed IP addresses and displays their activity information.
- **Suspicious IP Identification:** Automatically identifies IP addresses associated with generated security alerts.
- **Interactive Dashboard:** Displays security statistics, charts, and recent alerts.
- **Search and Filtering:** Allows users to search alerts and filter them by severity.
- **Desktop Notifications:** Provides browser-based notifications when new security alerts are detected.
- **Add IP Feature:** Allows users to add an IP address and generate simulated normal log entries for monitoring.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Monitoring and threat detection |
| FastAPI | Backend framework |
| SQLite | Database management |
| HTML | Dashboard structure |
| CSS | Dashboard styling |
| JavaScript | Dashboard interactions |
| Chart.js | Data visualization |
| Uvicorn | ASGI server |

## Project Structure

```text
SentinelLog/
│
├── sample_logs/
│   ├── access.log
│   └── auth.log
│
├── static/
│   ├── js/
│   │   └── script.js
│   └── style.css
│
├── templates/
│   └── index.html
│
├── main.py
├── database.py
├── detection_engine.py
├── monitor.py
├── access_parser.py
├── log_parser.py
├── log_reader.py
├── test.py
├── test_database.py
├── view_alerts.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

## Detection Rules

SentinelLog currently implements five rule-based detection mechanisms.

| Detection Type | Description | Severity |
|---|---|---|
| Brute Force | Detects repeated failed login attempts | MEDIUM / HIGH |
| SQL Injection | Detects suspicious SQL patterns | HIGH |
| XSS | Detects potentially malicious script patterns | HIGH |
| Path Traversal | Detects directory traversal patterns | HIGH |
| HTTP Scanning | Detects repeated HTTP 403/404 errors | HIGH |

### Brute Force Detection Thresholds

- 3 failed login attempts generate a MEDIUM alert.
- 5 failed login attempts generate a HIGH alert.

## How the System Works

1. The system monitors the configured `auth.log` and `access.log` files.
2. The monitoring module checks for newly appended log entries every 5 seconds.
3. The detection engine analyzes the new entries using predefined security rules.
4. When suspicious activity is identified, a security alert is generated.
5. Alerts and observed IP information are stored in the SQLite database.
6. The FastAPI backend provides data to the web dashboard.
7. The dashboard displays security alerts, statistics, charts, IP information, and notifications.

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/swaralik3110/SentinelLog.git
```

### 2. Navigate to the Project Directory

```bash
cd SentinelLog
```


### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

## Running the Project

The dashboard and log monitor run in separate terminals.

### Terminal 1 — Start the FastAPI Dashboard

```bash
python -m uvicorn main:app --reload
```

Open the dashboard in your browser:

http://127.0.0.1:8000

### Terminal 2 — Start the Log Monitor

Activate the virtual environment if necessary, then run:

```bash
python monitor.py
```

The monitor checks configured log files every 5 seconds.

## Database

SentinelLog uses SQLite to store:

- Security alerts
- Alert timestamps
- Source IP addresses
- Alert types
- Severity levels
- Alert descriptions
- Observed IP information

The database file is generated locally and is excluded from Git tracking.

## Project Limitations

- The current implementation monitors configured local log files and does not capture live network packets.
- Detection is based on predefined rules and patterns rather than machine learning.
- The system uses sample and simulated log entries for testing.
- Detection accuracy depends on the log formats and rules implemented.

## Future Improvements

- Integration with additional log sources.
- More advanced detection rules.
- Machine learning-based anomaly detection.
- MITRE ATT&CK technique mapping.
- Improved alert investigation and management.
- Enhanced reporting and analytics.

## Learning Outcomes

Through this project, I explored:

- Log monitoring and analysis.
- Common web security attack patterns.
- Rule-based threat detection.
- Python backend development.
- REST API development using FastAPI.
- Database integration using SQLite.
- Building interactive dashboards.
- Security alert generation and monitoring.

## Author

**Swarali Kulkarni**

Computer Science and Engineering Undergraduate

GitHub: [@swaralik3110](https://github.com/swaralik3110)

---

*SentinelLog — Monitoring Logs. Detecting Threats. Improving Security.*
