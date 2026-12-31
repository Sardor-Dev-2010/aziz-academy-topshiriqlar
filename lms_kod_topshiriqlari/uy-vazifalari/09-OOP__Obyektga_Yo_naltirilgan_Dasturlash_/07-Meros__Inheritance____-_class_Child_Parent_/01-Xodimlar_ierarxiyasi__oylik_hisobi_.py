import sys
class Xodim:
    def __init__(self, ism, asosiy): self.ism, self.asosiy = ism, asosiy
    def oylik(self): return self.asosiy
class Menejer(Xodim):
    def __init__(self, ism, asosiy, jamoa):
        super().__init__(ism, asosiy); self.jamoa=jamoa
    def oylik(self): return self.asosiy+self.jamoa*50000
class Direktor(Xodim):
    def oylik(self): return self.asosiy*2
lines=[l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
n=int(lines[0]); staff=[]
for i in range(n):
    p=lines[1+i].split()
    if p[0]=='xodim': staff.append(Xodim(p[1],int(p[2])))
    elif p[0]=='menejer': staff.append(Menejer(p[1],int(p[2]),int(p[3])))
    else: staff.append(Direktor(p[1],int(p[2])))
total=sum(s.oylik() for s in staff)
best=max(staff,key=lambda s:s.oylik())
print('Jami:', total)
print('Eng yuqori:', best.ism, best.oylik())
