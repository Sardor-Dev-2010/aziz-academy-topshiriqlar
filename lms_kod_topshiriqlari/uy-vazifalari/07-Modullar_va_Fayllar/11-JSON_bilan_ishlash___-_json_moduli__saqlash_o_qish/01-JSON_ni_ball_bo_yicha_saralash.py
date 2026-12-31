import sys, json
rows=json.loads(sys.stdin.read().strip())
for r in sorted(rows,key=lambda r:-r['ball']): print(f"{r['ism']}: {r['ball']}")
