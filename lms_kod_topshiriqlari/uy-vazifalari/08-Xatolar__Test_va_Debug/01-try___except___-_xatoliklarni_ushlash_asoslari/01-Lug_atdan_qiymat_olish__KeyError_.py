import sys
p=sys.stdin.read().split()
n=int(p[0]); d={p[1+2*i]:p[2+2*i] for i in range(n)}
try: print(d[p[1+2*n]])
except KeyError: print('kalit topilmadi')
