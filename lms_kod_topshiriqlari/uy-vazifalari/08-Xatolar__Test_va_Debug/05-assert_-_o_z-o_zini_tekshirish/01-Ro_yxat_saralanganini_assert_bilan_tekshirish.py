import sys
nums=[int(x) for x in sys.stdin.read().split()]
try:
    for i in range(len(nums)-1): assert nums[i]<=nums[i+1], 'saralanmagan'
    print('saralangan')
except AssertionError as e: print(e)
