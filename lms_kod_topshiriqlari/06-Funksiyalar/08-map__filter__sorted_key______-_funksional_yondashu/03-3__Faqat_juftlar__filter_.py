import sys
data = sys.stdin.read().split()
if data:
    nums = list(map(int, data))
    juft = filter(lambda x: x % 2 == 0, nums)
    print(' '.join(map(str, juft)))