import sys
lines=[l.rstrip('\n') for l in sys.stdin.read().splitlines()]
m=int(lines[0]); d={}
for line in lines[1:1+m]:
    p=line.split()
    if p[0]=='ADD': d[p[1]]=p[2]
    elif p[0]=='DEL': d.pop(p[1],None)
    elif p[0]=='GET': print(d.get(p[1],'topilmadi'))
    elif p[0]=='ALL':
        for k in sorted(d): print(f'{k}: {d[k]}')
