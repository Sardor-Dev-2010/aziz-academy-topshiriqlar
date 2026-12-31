import sys
v=[int(x) for x in sys.stdin.read().split()]
print(max(v[1:1+v[0]]))
