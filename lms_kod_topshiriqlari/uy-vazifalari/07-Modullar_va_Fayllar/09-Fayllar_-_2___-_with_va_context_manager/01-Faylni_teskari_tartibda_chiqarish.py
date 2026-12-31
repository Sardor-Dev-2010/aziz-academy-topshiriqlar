import sys
lines=[l.rstrip('\n') for l in sys.stdin.read().splitlines()]
n=int(lines[0])
for x in reversed(lines[1:1+n]): print(x)
