n = int(input())
d = {}
for _ in range(n):
    k, v = input().split()
    d[k] = v
query = input()
try:
    print(int(d[query]))
except KeyError:
    print('NOKEY')
except ValueError:
    print('BADVAL')
