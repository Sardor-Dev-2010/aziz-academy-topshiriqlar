import sys
s=sys.stdin.read().strip()
print(sum(int(c) for c in s))
