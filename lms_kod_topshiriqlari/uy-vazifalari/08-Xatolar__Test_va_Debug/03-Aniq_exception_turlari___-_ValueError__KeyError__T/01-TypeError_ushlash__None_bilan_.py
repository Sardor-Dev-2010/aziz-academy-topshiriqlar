import sys
p=sys.stdin.read().split(); n=int(p[0]); d={p[1+2*i]:int(p[2+2*i]) for i in range(n)}
try: print(d.get(p[1+2*n])+10)
except TypeError: print('TypeError')
