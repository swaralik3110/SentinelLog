# SentinelLog — Mini SIEM & Log Threat Analyzer

\<p align="center">   \<strong>A Python-based security monitoring system for detecting suspicious activities through log analysis.\</strong> \</p>

SentinelLog is a Mini Security Information and Event Management (SIEM) project developed using Python. It monitors configured authentication and access log files, identifies potentially suspicious activities using predefined detection rules, generates security alerts, and presents security events through an interactive web dashboard.

The project demonstrates how log monitoring and rule-based threat detection can help identify common security-related activities in a local or simulated environment.

---

## Key Features

- **Automated Log Monitoring:** Monitors authentication and access log files for newly appended entries every 5 seconds.
- **Brute Force Detection:** Identifies repeated failed login attempts using predefined thresholds.
- **SQL Injection Detection:** Identifies suspicious SQL query patterns.
- **Cross-Site Scripting (XSS) Detection:** Detects potentially malicious script patterns.
- **Path Traversal Detection:** Identifies suspicious directory traversal patterns.
- **HTTP Scanning Detection:** Identifies repeated HTTP 403 and 404 responses.
- **Alert Severity Classification:** Generates MEDIUM and HIGH severity alerts based on detection rules.
- **IP Address Monitoring:** Tracks observed IP addresses and their activity information.
- **Suspicious IP Identification:** Automatically identifies IP addresses associated with generated security alerts.
- **Interactive Security Dashboard:** Displays security statistics, recent alerts, and analytics charts.
- **Alert Search and Filtering:** Supports searching alerts and filtering them by severity.
- **Desktop Notifications:** Provides browser-based notifications for newly detected alerts.
- **Add IP Address:** Allows users to add an IP address and generate simulated normal log entries for monitoring.

---

## System Architecture

```text
                LOG FILES
             auth.log | access.log
                      |
                      v
                LOG MONITOR
             Checks every 5 seconds
                      |
                      v
               DETECTION ENGINE
             Predefined Security Rules
                      |
          +-----------+-----------+
          |           |           |
          v           v           v
       Brute       SQLi / XSS   HTTP Scanning
       Force       Path Traversal
                      |
                      v
                ALERT GENERATION
                      |
                      v
               SQLITE DATABASE
             Alerts and Observed IPs
                      |
                      v
                FASTAPI BACKEND
                      |
                      v
              WEB SECURITY DASHBOARD
           Charts | Alerts | IP Monitoring
                  Notifications
```

## Detection Mechanisms

SentinelLog currently implements five rule-based detection mechanisms.

| Detection Type | Description                             | Alert Severity |
| -------------- | --------------------------------------- | -------------- |
| Brute Force    | Repeated failed login attempts          | MEDIUM / HIGH  |
| SQL Injection  | Suspicious SQL query patterns           | HIGH           |
| XSS            | Potentially malicious script patterns   | HIGH           |
| Path Traversal | Suspicious directory traversal patterns | HIGH           |
| HTTP Scanning  | Repeated HTTP 403/404 responses         | HIGH           |

### Brute Force Detection Thresholds

The system uses predefined thresholds for failed login attempts:

- **3 failed attempts:** Generates a MEDIUM severity alert.
- **5 failed attempts:** Generates a HIGH severity alert.

### Alert Management

When a detection rule identifies suspicious activity:

1. The source IP address is identified.
2. An alert is generated with its detection type and severity.
3. The alert description and timestamp are recorded.
4. The alert is stored in the SQLite database.
5. The dashboard displays the security event.

Duplicate alerts with identical IP addresses, alert types, severity levels, and descriptions are suppressed.

---

## Technologies Used

| Technology | Purpose                                              |
| ---------- | ---------------------------------------------------- |
| Python     | Log monitoring and threat detection                  |
| FastAPI    | Backend web framework and API endpoints              |
| SQLite     | Storage of security alerts and observed IP addresses |
| HTML5      | Dashboard structure                                  |
| CSS3       | Dashboard styling                                    |
| JavaScript | Dashboard interactions and live updates              |
| Chart.js   | Security analytics and data visualization            |
| Uvicorn    | ASGI server                                          |

---

## Project Structure

```text
SentinelLog/
│
├── sample_logs/
│   ├── auth.log
│   └── access.log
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

---

## Installation and Setup

SentinelLog can be set up on Windows, macOS, and Linux.

### Prerequisites

- Python 3.10 or later.
- Git.
- A modern web browser.

### 1. Clone the Repository

Open a terminal and execute:

```bash
git clone https://github.com/swaralik3110/SentinelLog.git
cd SentinelLog
```

### 2. Create a Virtual Environment

**Windows:**

```powershell
python -m venv .venv
```

**macOS / Linux:**

```bash
python3 -m venv .venv
```

### 3. Activate the Virtual Environment

**Windows PowerShell:**

```powershell
.\.venv\Scripts\Activate.ps1
```

**Windows Command Prompt:**

```cmd
.venv\Scripts\activate.bat
```

**macOS / Linux:**

```bash
source .venv/bin/activate
```

### 4. Install Dependencies

With the virtual environment activated, run:

```bash
python -m pip install -r requirements.txt
```

On macOS or Linux, if necessary, use:

```bash
python3 -m pip install -r requirements.txt
```

---

## Running SentinelLog

The application uses two separate terminal sessions.

### Terminal 1 — Start the Dashboard

Activate the virtual environment and execute:

```bash
python -m uvicorn main:app --reload
```

On macOS or Linux, use `python3` if required:

```bash
python3 -m uvicorn main:app --reload
```

Open the following address in your browser:

[**http://127.0.0.1:8000**](http://127.0.0.1:8000)

### Terminal 2 — Start Log Monitoring

Open another terminal in the SentinelLog project directory.

Activate the virtual environment in this terminal and execute:

```bash
python monitor.py
```

On macOS or Linux, use:

```bash
python3 monitor.py
```

The monitoring process checks the configured log files every 5 seconds and processes newly appended log entries.

Keep both terminal sessions running while using the application.

### Stopping the Application

Press `CTRL + C` in each terminal to stop the respective process.

---

## Dashboard Capabilities

The SentinelLog dashboard provides the following functionality:

### Security Overview

Displays:

- Total security alerts.
- Failed login alerts.
- Suspicious IP addresses.
- High severity alerts.

### Security Analytics

Provides visual representations of:

- Alert severity distribution.
- Detected threat categories.

### Recent Security Alerts

Displays:

- Detection timestamp.
- Source IP address.
- Threat category.
- Severity.
- Alert description.

### IP Monitoring

Tracks observed IP addresses and displays:

- IP address.
- First observed time.
- Last observed time.
- Number of occurrences.
- IP status: Normal or Suspicious.

### Notifications

Provides browser-based desktop notifications when new security alerts are detected, subject to browser notification permissions.

---

## Database

SentinelLog uses SQLite for local data storage.

The database maintains two main categories of information:

**1. Security Alerts**

- Alert ID.
- Timestamp.
- Source IP address.
- Alert type.
- Severity.
- Description.

**2. Observed IP Addresses**

- IP address.
- First seen timestamp.
- Last seen timestamp.
- Number of occurrences.

The database file is generated locally and excluded from version control through `.gitignore`.

---

## Limitations

- SentinelLog monitors configured local log files rather than capturing live network packets.
- The current implementation uses predefined rule-based detection rather than machine learning.
- Sample and simulated log entries are used to demonstrate detection functionality.
- Detection depends on the supported log formats and implemented patterns.
- The current monitoring configuration is intended for local project demonstration and is not a production-grade SIEM deployment.

---

## Future Enhancements

Potential improvements include:

- Integration with additional log sources.
- More advanced security detection rules.
- Machine learning-based anomaly detection.
- MITRE ATT&CK framework mapping.
- Advanced alert investigation and management.
- Enhanced security reporting and analytics.
- Support for centralized monitoring of multiple systems.

---

## Learning Outcomes

Developing SentinelLog provided practical exposure to:

- Log monitoring and analysis.
- Common web security attack patterns.
- Rule-based threat detection.
- Python programming.
- Backend development using FastAPI.
- Database integration using SQLite.
- REST API development.
- Interactive dashboard development.
- Security alert generation and management.

---

## Author

**Swarali Kulkarni**

Computer Science and Engineering Undergraduate

GitHub: [swaralik3110](https://github.com/swaralik3110)

**Project Repository:** [SentinelLog](https://github.com/swaralik3110/SentinelLog)

---

\<p align="center">
&#x20; \<strong>SentinelLog — Monitoring Logs. Detecting Threats. Improving Security.\</strong>
\</p>
