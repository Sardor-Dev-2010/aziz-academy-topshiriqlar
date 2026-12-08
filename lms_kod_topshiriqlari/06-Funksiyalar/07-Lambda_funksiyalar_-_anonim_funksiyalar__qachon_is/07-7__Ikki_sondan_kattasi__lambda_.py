import sys
kattaroq = lambda a, b: a if a > b else b
data = sys.stdin.read().split()
if data:
    print(kattaroq(int(data[0]), int(data[1])))