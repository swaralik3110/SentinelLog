
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).parent
db_file = BASE_DIR / "sentinel.db"

connection = sqlite3.connect(db_file)
cursor = connection.cursor()

cursor.execute("SELECT * FROM alerts")

alerts = cursor.fetchall()

print("\nSENTINELLOG - STORED ALERTS")
print("---------------------------")

for alert in alerts:
    print("ID:", alert[0])
    print("Timestamp:", alert[1])
    print("Source IP:", alert[2])
    print("Alert Type:", alert[3])
    print("Severity:", alert[4])
    print("Description:", alert[5])
    print("---------------------------")

connection.close()
