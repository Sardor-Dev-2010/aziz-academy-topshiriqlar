import sys, csv
lines=[l.rstrip('\n') for l in sys.stdin.read().splitlines()]
n=int(lines[0])
rows=list(csv.reader(lines[1:1+n]))
for r in sorted(rows[1:], key=lambda r:int(r[1])): print(r[0]+','+r[1])
