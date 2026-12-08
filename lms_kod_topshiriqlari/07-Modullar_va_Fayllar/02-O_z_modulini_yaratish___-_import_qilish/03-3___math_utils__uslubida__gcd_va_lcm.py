import math

def gcd(a, b):
    return math.gcd(a, b)

def lcm(a, b):
    g = math.gcd(a, b)
    if g == 0:
        return 0
    return abs(a) // g * abs(b)

a, b = map(int, input().split())
print(gcd(a, b))
print(lcm(a, b))