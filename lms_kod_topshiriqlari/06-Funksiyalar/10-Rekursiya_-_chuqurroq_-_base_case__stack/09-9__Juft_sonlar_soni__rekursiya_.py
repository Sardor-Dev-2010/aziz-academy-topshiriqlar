import sys

def juftlar(arr, i):
    if i == len(arr):
        return 0
    qosh = 1 if arr[i] % 2 == 0 else 0
    return qosh + juftlar(arr, i + 1)

data = sys.stdin.read().split()
if data:
    nums = list(map(int, data))
    print(juftlar(nums, 0))