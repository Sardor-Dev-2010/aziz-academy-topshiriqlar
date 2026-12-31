import sys
lines=[l.rstrip('\n') for l in sys.stdin.read().splitlines()]
n=int(lines[0]); words=[w for x in lines[1:1+n] for w in x.split()]
print(len(words)); print(len(set(words)))
