import sys, json
d=json.loads(sys.stdin.read().strip())
print(d['ism']); print(d['yosh'])
