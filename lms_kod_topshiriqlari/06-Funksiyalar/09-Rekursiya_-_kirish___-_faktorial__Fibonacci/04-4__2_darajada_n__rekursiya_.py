import sys

def daraja2(n):
    if n == 0:
        return 1
    return 2 * daraja2(n - 1)

data = sys.stdin.read().split()
if data:
    print(daraja2(int(data[0])))