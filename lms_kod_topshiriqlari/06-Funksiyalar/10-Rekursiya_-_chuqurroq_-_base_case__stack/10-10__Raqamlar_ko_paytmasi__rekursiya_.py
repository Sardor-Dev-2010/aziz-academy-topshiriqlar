import sys

def kopaytma(n):
    if n < 10:
        return n
    return (n % 10) * kopaytma(n // 10)

data = sys.stdin.read().split()
if data:
    print(kopaytma(int(data[0])))