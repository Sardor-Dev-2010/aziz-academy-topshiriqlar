n = int(input())
nums = [int(input()) for _ in range(n)]
with open('w10.txt', 'w') as f:
    for x in nums:
        f.write(str(x) + '\n')
best = None
with open('w10.txt') as f:
    for l in f:
        v = int(l.strip())
        best = v if best is None else max(best, v)
print(best)
