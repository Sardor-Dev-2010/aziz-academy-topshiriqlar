import sys
data = sys.stdin.read().split()
if data:
    nums = list(map(int, data))
    print(' '.join(map(str, map(lambda x: x * x, nums))))