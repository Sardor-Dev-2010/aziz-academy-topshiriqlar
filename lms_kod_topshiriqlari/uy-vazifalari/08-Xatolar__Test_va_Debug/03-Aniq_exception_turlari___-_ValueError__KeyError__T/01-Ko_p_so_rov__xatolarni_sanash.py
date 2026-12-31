import sys
lines=[l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
n=int(lines[0]); d={}
for i in range(n):
    k,v=lines[1+i].split(None,1); d[k]=v
m=int(lines[1+n]); ke=0; ve=0
for k in lines[2+n:2+n+m]:
    try: print(int(d[k]))
    except KeyError: ke+=1
    except ValueError: ve+=1
print(ke, ve)
