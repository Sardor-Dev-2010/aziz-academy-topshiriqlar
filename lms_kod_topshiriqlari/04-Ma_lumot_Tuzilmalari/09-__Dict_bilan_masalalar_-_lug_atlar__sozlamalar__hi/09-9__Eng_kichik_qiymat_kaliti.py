n = int(input())
d = {}
for i in range(n):
    k, v = input().split()
    d[k] = int(v)
print(min(d, key=d.get))