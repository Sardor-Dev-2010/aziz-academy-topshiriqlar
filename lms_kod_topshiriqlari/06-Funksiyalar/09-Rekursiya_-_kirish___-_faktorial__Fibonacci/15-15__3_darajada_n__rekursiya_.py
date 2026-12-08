import sys

def daraja3(n):
    if n == 0:
        return 1
    return 3 * daraja3(n - 1)

data = sys.stdin.read().split()
if data:
    print(daraja3(int(data[0])))