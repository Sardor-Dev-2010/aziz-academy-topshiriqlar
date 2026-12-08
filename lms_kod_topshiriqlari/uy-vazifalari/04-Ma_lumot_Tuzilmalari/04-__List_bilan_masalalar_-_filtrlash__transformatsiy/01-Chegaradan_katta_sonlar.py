nums = [int(x) for x in input().split()]
t = int(input())
res = []
for x in nums:
    if x > t:
        res.append(x)
print(*res)