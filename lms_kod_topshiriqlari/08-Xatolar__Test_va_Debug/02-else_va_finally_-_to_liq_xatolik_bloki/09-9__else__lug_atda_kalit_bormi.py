n = int(input())
d = {}
for _ in range(n):
    k, v = input().split()
    d[k] = int(v)
query = input()
try:
    d[query]
except KeyError:
    print('NOKEY')
else:
    print('VALUE')
