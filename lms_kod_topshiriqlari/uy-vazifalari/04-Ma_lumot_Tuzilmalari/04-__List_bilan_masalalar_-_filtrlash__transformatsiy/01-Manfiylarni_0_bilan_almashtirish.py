nums = [int(x) for x in input().split()]
res = []
for x in nums:
    if x < 0:
        res.append(0)
    else:
        res.append(x)
print(*res)