import sys

def average(nums):
    jami = 0
    for x in nums:
        jami += x
    return jami // len(nums)

data = sys.stdin.read().split()
if data:
    nums = list(map(int, data))
    print(average(nums))