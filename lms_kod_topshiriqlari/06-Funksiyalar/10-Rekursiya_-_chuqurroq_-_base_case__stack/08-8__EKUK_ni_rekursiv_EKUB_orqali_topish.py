import sys

def gcd(a, b):
    if b == 0:
        return a
    return gcd(b, a % b)

data = sys.stdin.read().split()
if data:
    a, b = int(data[0]), int(data[1])
    print(a * b // gcd(a, b))