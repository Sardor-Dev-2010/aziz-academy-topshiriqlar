import sys

def yigindi(n):
    if n == 0:
        return 0
    return n % 10 + yigindi(n // 10)

def ildiz(n):
    if n == 0:
        return 0
    if n < 10:
        return n
    return ildiz(yigindi(n))

data = sys.stdin.read().split()
if data:
    print(ildiz(int(data[0])))