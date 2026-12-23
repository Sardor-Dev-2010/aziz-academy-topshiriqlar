n = int(input())
d = {}
for _ in range(n):
    line = input()
    k, v = line.split('=', 1)
    d[k] = v
print(len(d))
