from datetime import date

d = date.fromisoformat(input().strip())
print("WORKDAY" if d.weekday() < 5 else "WEEKEND")