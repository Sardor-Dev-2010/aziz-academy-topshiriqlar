n = int(input())
nums = [int(input()) for _ in range(n)]
if n == 0:
    print(0)
elif n == 1:
    print(nums[0])
else:
    print(max(nums) - min(nums))
