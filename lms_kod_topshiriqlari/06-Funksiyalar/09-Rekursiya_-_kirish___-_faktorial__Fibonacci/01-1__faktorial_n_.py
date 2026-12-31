import sys

def faktorial(n):
    if n == 0:
        return 1
    return n * faktorial(n - 1)

data = sys.stdin.read().split()
if data:
    print(faktorial(int(data[0])))