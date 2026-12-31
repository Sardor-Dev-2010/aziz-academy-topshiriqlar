import sys
v=[int(x) for x in sys.stdin.read().split()]
n=v[0]
for i in range(n):
    a,b=v[1+2*i],v[2+2*i]
    print(a//b if b!=0 else 'xato')
