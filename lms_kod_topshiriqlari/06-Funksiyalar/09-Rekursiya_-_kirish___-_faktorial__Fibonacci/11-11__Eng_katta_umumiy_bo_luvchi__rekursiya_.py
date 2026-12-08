import sys

def ekub(a, b):
    if b == 0:
        return a
    return ekub(b, a % b)

data = sys.stdin.read().split()
if data:
    print(ekub(int(data[0]), int(data[1])))