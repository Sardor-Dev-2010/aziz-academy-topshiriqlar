import sys
v=[int(x) for x in sys.stdin.read().split()]
print(f'{sum(v[1:1+v[0]])/v[0]:.2f}')
