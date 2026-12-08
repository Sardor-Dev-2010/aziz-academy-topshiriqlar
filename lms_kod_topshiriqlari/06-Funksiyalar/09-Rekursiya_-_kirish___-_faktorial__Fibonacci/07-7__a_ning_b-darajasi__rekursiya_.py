import sys

def daraja(a, b):
    if b == 0:
        return 1
    return a * daraja(a, b - 1)

data = sys.stdin.read().split()
if data:
    print(daraja(int(data[0]), int(data[1])))