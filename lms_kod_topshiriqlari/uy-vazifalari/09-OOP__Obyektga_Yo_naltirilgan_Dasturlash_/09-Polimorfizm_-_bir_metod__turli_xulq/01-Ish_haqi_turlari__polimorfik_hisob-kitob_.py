import sys
class SoatlikIshchi:
    def __init__(self,s,st): self.s,self.st=s,st
    def oylik(self): return self.s*self.st
class OylikIshchi:
    def __init__(self,m): self.m=m
    def oylik(self): return self.m
class Ishbay:
    def __init__(self,d,n): self.d,self.n=d,n
    def oylik(self): return self.d*self.n
lines=[l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
n=int(lines[0]); workers=[]
for i in range(n):
    p=lines[1+i].split()
    if p[0]=='soatlik': workers.append(SoatlikIshchi(int(p[1]),int(p[2])))
    elif p[0]=='oylik': workers.append(OylikIshchi(int(p[1])))
    else: workers.append(Ishbay(int(p[1]),int(p[2])))
total=0
for w in workers:
    v=w.oylik(); total+=v; print(v)
print('Jami:', total)
