n = int(input())
d = {}
for _ in range(n):
    k, v = input().split()
    d[k] = v
query = input()
try:
    if query not in d:
        raise KeyError
    print('FOUND')
except KeyError:
    print('NOKEY')
