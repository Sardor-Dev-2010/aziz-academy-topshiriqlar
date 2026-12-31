import sys, csv
lines=[l.rstrip('\n') for l in sys.stdin.read().splitlines()]
n=int(lines[0])
rows=list(csv.reader(lines[1:1+n]))
for r in rows[1:]: print(r[0])
