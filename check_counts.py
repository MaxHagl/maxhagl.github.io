"""Run with Python 3.9+ and the path to flows_minimal.csv. Prints aggregates only."""
import csv
import sys
from collections import Counter
from datetime import datetime
from zoneinfo import ZoneInfo

zone = ZoneInfo("America/Chicago")
events, alerts, categories = Counter(), Counter(), Counter()
priority = []
start = end = None
with open(sys.argv[1], newline="", encoding="utf-8") as source:
    for row in csv.DictReader(source):
        when = datetime.fromisoformat(row["_ts_utc"]).astimezone(zone)
        start = min(start or when, when)
        end = max(end or when, when)
        hour = when.replace(minute=0, second=0, microsecond=0)
        events[hour] += 1
        if row["event_type"] == "alert":
            alerts[hour] += 1
            severity = row["alert.severity"]
            categories[severity, row["alert.category"]] += 1
            if severity == "1":
                priority.append(row)

print(start, end)
print("Events", sum(events.values()), "Alerts", sum(alerts.values()))
for hour in sorted(events):
    print(hour, events[hour], alerts[hour])
for group, count in categories.most_common():
    print(group, count)
if len(priority) == 2:
    a, b = priority
    print("First priority timestamp", datetime.fromisoformat(a["_ts_utc"]).astimezone(zone))
    print("Differing columns", [k for k in a if a[k] != b[k]])
