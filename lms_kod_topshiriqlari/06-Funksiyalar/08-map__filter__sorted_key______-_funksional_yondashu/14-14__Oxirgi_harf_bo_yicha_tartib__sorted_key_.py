import sys
data = sys.stdin.read().split()
if data:
    nums = list(map(int, data))
    print(sum(nums))