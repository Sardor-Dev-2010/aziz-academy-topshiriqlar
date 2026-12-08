import sys

def sum_list(nums):
    jami = 0
    for x in nums:
        jami += x
    return jami

data = sys.stdin.read().split()
if data:
    nums = list(map(int, data))
    print(sum_list(nums))