import sys
kvadrat = lambda x: x*x
data = sys.stdin.read().split()
if data:
    print(kvadrat(int(data[0])))