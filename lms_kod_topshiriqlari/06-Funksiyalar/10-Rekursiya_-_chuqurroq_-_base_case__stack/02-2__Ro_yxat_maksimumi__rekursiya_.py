import sys

def maks(arr, i):
    if i == len(arr) - 1:
        return arr[i]
    keyin = maks(arr, i + 1)
    return arr[i] if arr[i] > keyin else keyin

data = sys.stdin.read().split()
if data:
    nums = list(map(int, data))
    print(maks(nums, 0))