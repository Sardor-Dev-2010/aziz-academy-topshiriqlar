n = int(input())
d = {}
for _ in range(n):
    k, v = input().split()
    d[k] = v
query = input()
try:
    assert query in d
    print('FOUND')
except AssertionError:
    print('NOKEY')
