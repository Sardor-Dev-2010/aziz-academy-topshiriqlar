import sys
class Kvadrat:
    def __init__(self,a): self.a=a
    def yuza(self): return self.a*self.a
class Togri:
    def __init__(self,a,b): self.a,self.b=a,b
    def yuza(self): return self.a*self.b
class Doira:
    def __init__(self,r): self.r=r
    def yuza(self): return 3*self.r*self.r
lines=[l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
n=int(lines[0]); shapes=[]
for i in range(n):
    p=lines[1+i].split()
    if p[0]=='kvadrat': shapes.append(Kvadrat(int(p[1])))
    elif p[0]=='togri': shapes.append(Togri(int(p[1]),int(p[2])))
    else: shapes.append(Doira(int(p[1])))
print(sum(s.yuza() for s in shapes))
