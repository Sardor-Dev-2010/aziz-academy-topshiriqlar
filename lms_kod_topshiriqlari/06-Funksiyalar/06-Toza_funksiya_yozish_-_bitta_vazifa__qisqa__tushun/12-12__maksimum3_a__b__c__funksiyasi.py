import sys
def maksimum3(a, b, c):
    m = a
    if b > m:
        m = b
    if c > m:
        m = c
    return m
data = sys.stdin.read().split()
if data:
    print(maksimum3(int(data[0]), int(data[1]), int(data[2])))