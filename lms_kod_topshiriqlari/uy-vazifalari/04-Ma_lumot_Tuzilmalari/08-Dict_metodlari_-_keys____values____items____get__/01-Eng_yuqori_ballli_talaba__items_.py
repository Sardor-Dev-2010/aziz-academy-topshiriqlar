n = int(input())
d = {}
for _ in range(n):
    p = input().split()
    d[p[0]] = int(p[1])
best_name = None
best = -1
for k in sorted(d):
    if d[k] > best:
        best = d[k]
        best_name = k
print(best_name, best)