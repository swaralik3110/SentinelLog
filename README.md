# SentinelLog — Mini-SIEM & Log Threat Analyzer

SentinelLog is a beginner-friendly cybersecurity project that monitors log files and detects suspicious activities using predefined threat detection rules.

## Features

- **Brute Force Detection:** Detects repeated failed login attempts.
- **SQL Injection Detection:** Identifies suspicious SQL injection patterns.
- **XSS Detection:** Detects possible Cross-Site Scripting attempts.
- **Path Traversal Detection:** Identifies suspicious file path requests.
- **HTTP Scanning Detection:** Detects repeated HTTP 403 and 404 errors.
- **Real-Time Monitoring:** Checks log files for newly added entries.
- **Security Dashboard:** Displays alerts, statistics, charts and recent activity.
- **Alert Management:** Stores security alerts in an SQLite database.
- **Notifications:** Provides dashboard toast notifications and browser desktop notifications.
- **Search and Filtering:** Allows users to search and filter security alerts.

## Technologies Used

- Python
- FastAPI
- SQLite
- HTML
- CSS
- JavaScript
- Chart.js

## Project Structure

```text
SentinelLog/
│
├── sample_logs/
│   ├── auth.log
│   └── access.log
│
├── static/
│   └── js/
│       └── script.js
│
├── templates/
│   └── index.html
│
├── main.py
├── database.py
├── detection_engine.py
├── monitor.py
├── view_alerts.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open the Project Folder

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

## How to Run SentinelLog

### 1. Start the FastAPI Dashboard

Open the first terminal and run:

```bash
python -m uvicorn main:app --reload
```

### 2. Open the Dashboard

Visit the following address in your browser:

`http://127.0.0.1:8000`

### 3. Start the Log Monitor

Open a second terminal, activate the virtual environment and run:

```bash
python monitor.py
```

The monitor checks the configured sample log files every five seconds for new entries.

### 4. Test Detection Rules

Add new sample entries to the following files:

- `sample_logs/auth.log` — Test Brute Force detection.
- `sample_logs/access.log` — Test SQL Injection, XSS, Path Traversal and HTTP Scanning detection.

Save the files and observe the generated alerts on the dashboard.

## Detection Rules

| Detection Type | Description                                     |
| -------------- | ----------------------------------------------- |
| Brute Force    | Detects repeated failed login attempts.         |
| SQL Injection  | Identifies suspicious SQL injection patterns.   |
| XSS            | Detects possible Cross-Site Scripting attempts. |
| Path Traversal | Identifies suspicious file path requests.       |
| HTTP Scanning  | Detects repeated HTTP 403 and 404 responses.    |

## Project Scope and Limitations

SentinelLog is an educational cybersecurity prototype that monitors locally configured sample log files using predefined detection rules.

It is not a production-ready SIEM solution and does not automatically monitor all network traffic or external systems.

## Author

Developed as a student cybersecurity project.
