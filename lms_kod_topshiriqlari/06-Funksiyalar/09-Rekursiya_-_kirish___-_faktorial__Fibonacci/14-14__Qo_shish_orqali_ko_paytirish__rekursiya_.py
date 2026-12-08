import sys

def kopay(a, b):
    if b == 0:
        return 0
    return a + kopay(a, b - 1)

data = sys.stdin.read().split()
if data:
    print(kopay(int(data[0]), int(data[1])))