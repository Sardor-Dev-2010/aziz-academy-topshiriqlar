import sys
absolyut = lambda x: abs(x)
data = sys.stdin.read().split()
if data:
    print(absolyut(int(data[0])))