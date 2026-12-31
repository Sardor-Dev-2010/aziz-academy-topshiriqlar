import sys
lines=[l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
n=int(lines[0]); d={}
for i in range(n):
    k,v=lines[1+i].split(); d[k]=int(v)
key=lines[1+n]; qty=lines[2+n]
try: print(d[key]*int(qty))
except KeyError: print('KeyError')
except ValueError: print('ValueError')
