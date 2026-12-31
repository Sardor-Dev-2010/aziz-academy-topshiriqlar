n = int(input())
d = {}
for i in range(n):
    k, v = input().split()
    d[k] = int(v)
print(max(d, key=d.get))