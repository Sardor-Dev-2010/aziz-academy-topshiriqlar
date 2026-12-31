import sys
p=sys.stdin.read().split(); n=int(p[0]); d={p[1+2*i]:p[2+2*i] for i in range(n)}
try: print(int(d.get(p[1+2*n]))*2)
except ValueError: print('ValueError')
except TypeError: print('TypeError')
