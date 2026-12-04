from datetime import datetime
d = datetime.fromisoformat(input().strip())
print(d.strftime('%d.%m.%Y'))