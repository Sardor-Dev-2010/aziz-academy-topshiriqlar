import sys
n = int(sys.stdin.read().split()[0])
def cache():
    res = []
    for i in range(1, n + 1):
        res.append(i * i)
    return res
print(' '.join(str(v) for v in cache()))