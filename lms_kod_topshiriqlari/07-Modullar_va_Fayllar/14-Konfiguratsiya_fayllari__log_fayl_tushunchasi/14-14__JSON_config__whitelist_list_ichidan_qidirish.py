import json
obj = json.loads(input())
item = input().strip()
print('YES' if item in obj['whitelist'] else 'NO')
