import sys

def kvad_yig(n):
    if n == 1:
        return 1
    return n * n + kvad_yig(n - 1)

data = sys.stdin.read().split()
if data:
    print(kvad_yig(int(data[0])))