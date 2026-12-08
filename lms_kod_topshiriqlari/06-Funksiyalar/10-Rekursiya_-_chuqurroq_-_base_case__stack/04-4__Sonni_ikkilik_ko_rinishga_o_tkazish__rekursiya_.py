import sys

def ikkilik(n):
    if n == 0:
        return '0'
    if n == 1:
        return '1'
    return ikkilik(n // 2) + str(n % 2)

data = sys.stdin.read().split()
if data:
    print(ikkilik(int(data[0])))