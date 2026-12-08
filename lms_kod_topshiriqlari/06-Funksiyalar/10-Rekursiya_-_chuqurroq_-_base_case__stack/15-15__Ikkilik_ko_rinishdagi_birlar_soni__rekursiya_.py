import sys

def birlar(n):
    if n == 0:
        return 0
    return n % 2 + birlar(n // 2)

data = sys.stdin.read().split()
if data:
    print(birlar(int(data[0])))