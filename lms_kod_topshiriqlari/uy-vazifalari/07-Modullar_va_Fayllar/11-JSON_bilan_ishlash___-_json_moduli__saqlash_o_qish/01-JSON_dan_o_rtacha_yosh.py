import sys, json
rows=json.loads(sys.stdin.read().strip())
s=sum(r['yosh'] for r in rows)
print(s); print(round(s/len(rows),2))
