import sys

def royxat_yig(arr, i):
    if i == len(arr):
        return 0
    return arr[i] + royxat_yig(arr, i + 1)

data = sys.stdin.read().split()
if data:
    nums = list(map(int, data))
    print(royxat_yig(nums, 0))