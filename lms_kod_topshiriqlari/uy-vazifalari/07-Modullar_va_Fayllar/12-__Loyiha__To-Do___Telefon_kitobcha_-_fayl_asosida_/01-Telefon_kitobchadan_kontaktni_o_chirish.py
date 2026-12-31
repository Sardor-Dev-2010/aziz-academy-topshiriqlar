import sys
p=sys.stdin.read().split()
n=int(p[0]); d={p[1+2*i]:p[2+2*i] for i in range(n)}
d.pop(p[1+2*n],None)
for k in sorted(d): print(f'{k}: {d[k]}')
