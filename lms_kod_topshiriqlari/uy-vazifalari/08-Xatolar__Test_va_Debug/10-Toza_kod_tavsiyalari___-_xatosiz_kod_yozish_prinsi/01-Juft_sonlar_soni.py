import sys
v=[int(x) for x in sys.stdin.read().split()]
print(sum(1 for x in v[1:1+v[0]] if x%2==0))
