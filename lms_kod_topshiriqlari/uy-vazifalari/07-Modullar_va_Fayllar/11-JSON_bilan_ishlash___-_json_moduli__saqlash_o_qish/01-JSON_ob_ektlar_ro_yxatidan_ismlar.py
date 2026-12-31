import sys, json
rows=json.loads(sys.stdin.read().strip())
for r in rows: print(r['ism'])
