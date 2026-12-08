import sys

def teskari(arr, i):
    if i == len(arr) - 1:
        return str(arr[i])
    return teskari(arr, i + 1) + ' ' + str(arr[i])

data = sys.stdin.read().split()
if data:
    nums = list(map(int, data))
    print(teskari(nums, 0))