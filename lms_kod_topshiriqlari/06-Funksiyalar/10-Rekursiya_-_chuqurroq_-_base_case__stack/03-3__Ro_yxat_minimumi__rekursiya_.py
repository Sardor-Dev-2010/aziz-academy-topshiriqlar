import sys

def kam(arr, i):
    if i == len(arr) - 1:
        return arr[i]
    keyin = kam(arr, i + 1)
    return arr[i] if arr[i] < keyin else keyin

data = sys.stdin.read().split()
if data:
    nums = list(map(int, data))
    print(kam(nums, 0))