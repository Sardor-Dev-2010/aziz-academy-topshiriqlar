import sys
lines=[l.rstrip('\n') for l in sys.stdin.read().splitlines()]
n=int(lines[0]); items=lines[1:1+n]
for i,x in enumerate(items,1): print(f'{i}: {x}')
