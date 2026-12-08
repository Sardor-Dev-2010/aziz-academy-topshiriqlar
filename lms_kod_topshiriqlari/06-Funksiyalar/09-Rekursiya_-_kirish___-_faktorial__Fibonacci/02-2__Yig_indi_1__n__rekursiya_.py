import sys

def yigindi(n):
    if n <= 1:
        return n
    return n + yigindi(n - 1)

data = sys.stdin.read().split()
if data:
    print(yigindi(int(data[0])))