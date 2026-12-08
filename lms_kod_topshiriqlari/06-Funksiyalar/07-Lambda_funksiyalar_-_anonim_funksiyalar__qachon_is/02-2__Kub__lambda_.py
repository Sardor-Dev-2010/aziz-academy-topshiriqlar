import sys
kub = lambda x: x**3
data = sys.stdin.read().split()
if data:
    print(kub(int(data[0])))