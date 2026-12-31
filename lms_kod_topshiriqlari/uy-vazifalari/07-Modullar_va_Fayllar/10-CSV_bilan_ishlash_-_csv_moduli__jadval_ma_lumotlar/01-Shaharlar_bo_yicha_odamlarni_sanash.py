import sys, csv
from collections import Counter
lines=[l.rstrip('\n') for l in sys.stdin.read().splitlines()]
n=int(lines[0])
rows=list(csv.reader(lines[1:1+n]))
c=Counter(r[1] for r in rows[1:])
for city in sorted(c): print(f'{city}: {c[city]}')
