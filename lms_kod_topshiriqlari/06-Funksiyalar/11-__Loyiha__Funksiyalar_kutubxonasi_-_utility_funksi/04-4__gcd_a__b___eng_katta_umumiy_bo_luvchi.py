import sys

def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a

data = sys.stdin.read().split()
if data:
    print(gcd(int(data[0]), int(data[1])))