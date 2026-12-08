import sys
data = sys.stdin.read().split()
if data:
    nums = list(map(int, data))
    katta = filter(lambda x: x > 5, nums)
    print(' '.join(map(str, katta)))