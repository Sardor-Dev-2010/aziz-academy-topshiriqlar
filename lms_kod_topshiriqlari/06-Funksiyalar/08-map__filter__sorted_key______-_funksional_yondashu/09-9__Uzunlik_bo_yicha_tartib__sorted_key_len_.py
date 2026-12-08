import sys
data = sys.stdin.read().split()
if data:
    print(' '.join(sorted(data, key=len)))