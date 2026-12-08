nums = input().split()
res = []
for i in range(len(nums) - 1, -1, -1):
    res.append(nums[i])
print(' '.join(res))