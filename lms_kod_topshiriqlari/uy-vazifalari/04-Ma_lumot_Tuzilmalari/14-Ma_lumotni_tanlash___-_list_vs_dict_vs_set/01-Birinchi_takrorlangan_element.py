vals = input().split()
seen = set()
ans = 'yoq'
for x in vals:
    if x in seen:
        ans = x
        break
    seen.add(x)
print(ans)