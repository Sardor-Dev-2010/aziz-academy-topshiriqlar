import sys
lines=[l.rstrip('\n') for l in sys.stdin.read().splitlines()]
n=int(lines[0])
for i,x in enumerate(lines[1:1+n],1): print(f'{i}. {x}')
