import sys
data = sys.stdin.read().split()
if data:
    print(' '.join(map(str.upper, data)))