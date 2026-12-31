import sys
p=sys.stdin.read().split()
n=int(p[0]); d={p[1+2*i]:p[2+2*i] for i in range(n)}
print(d.get(p[1+2*n],'topilmadi'))
