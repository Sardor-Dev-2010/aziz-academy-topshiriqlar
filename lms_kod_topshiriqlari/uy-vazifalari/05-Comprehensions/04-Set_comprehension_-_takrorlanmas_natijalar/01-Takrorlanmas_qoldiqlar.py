nums = list(map(int, input().split()))
res = list({x % 3 for x in nums})
res.sort()
print(res)