nums = [int(x) for x in input().split()]
res = []
for x in nums:
    if x % 2 == 0:
        res.append(x)
print(*res)