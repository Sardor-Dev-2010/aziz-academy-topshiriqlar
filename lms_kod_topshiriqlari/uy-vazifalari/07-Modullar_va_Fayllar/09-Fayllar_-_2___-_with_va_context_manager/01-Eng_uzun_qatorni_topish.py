import sys
lines=[l.rstrip('\n') for l in sys.stdin.read().splitlines()]
n=int(lines[0]); items=lines[1:1+n]
best=items[0]
for x in items:
    if len(x)>len(best): best=x
print(best)
