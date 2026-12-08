N = int(input())
d = {}
for _ in range(N):
    p = input().split()
    d[p[0]] = p[1]
key = input().strip()
print(d.get(key, "Yo'q"))