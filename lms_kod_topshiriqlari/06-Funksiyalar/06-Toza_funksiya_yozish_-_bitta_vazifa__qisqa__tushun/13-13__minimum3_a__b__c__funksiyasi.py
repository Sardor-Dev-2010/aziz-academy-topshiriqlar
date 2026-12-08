import sys
def minimum3(a, b, c):
    m = a
    if b < m:
        m = b
    if c < m:
        m = c
    return m
data = sys.stdin.read().split()
if data:
    print(minimum3(int(data[0]), int(data[1]), int(data[2])))