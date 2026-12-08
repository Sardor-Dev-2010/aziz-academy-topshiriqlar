import sys

def fibonacci(n):
    if n == 0:
        return 0
    a, b = 0, 1
    i = 1
    while i < n:
        a, b = b, a + b
        i += 1
    return b

data = sys.stdin.read().split()
if data:
    print(fibonacci(int(data[0])))