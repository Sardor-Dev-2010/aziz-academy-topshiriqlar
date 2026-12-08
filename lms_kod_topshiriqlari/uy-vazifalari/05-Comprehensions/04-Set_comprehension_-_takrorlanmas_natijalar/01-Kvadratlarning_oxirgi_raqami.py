nums = list(map(int, input().split()))
res = list({(x * x) % 10 for x in nums})
res.sort()
print(res)