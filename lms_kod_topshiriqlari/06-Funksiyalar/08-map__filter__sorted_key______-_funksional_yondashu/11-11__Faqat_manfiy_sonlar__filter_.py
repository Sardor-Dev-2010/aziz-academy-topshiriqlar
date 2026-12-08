import sys
data = sys.stdin.read().split()
if data:
    nums = list(map(int, data))
    manfiy = filter(lambda x: x < 0, nums)
    print(' '.join(map(str, manfiy)))