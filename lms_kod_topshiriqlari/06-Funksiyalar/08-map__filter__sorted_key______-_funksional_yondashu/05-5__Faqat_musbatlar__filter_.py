import sys
data = sys.stdin.read().split()
if data:
    nums = list(map(int, data))
    musbat = filter(lambda x: x > 0, nums)
    print(' '.join(map(str, musbat)))