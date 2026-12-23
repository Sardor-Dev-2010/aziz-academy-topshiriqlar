n = int(input())
d = {}
for _ in range(n):
    k, v = input().split()
    d[k] = v
query = input()
print(d[query] if query in d else 'NOKEY')
