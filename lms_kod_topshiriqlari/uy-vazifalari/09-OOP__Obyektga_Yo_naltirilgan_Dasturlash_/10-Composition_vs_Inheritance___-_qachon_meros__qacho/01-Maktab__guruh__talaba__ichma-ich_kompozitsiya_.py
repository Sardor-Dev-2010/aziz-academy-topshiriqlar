import sys
class Talaba:
    def __init__(self, ism, ball): self.ism, self.ball = ism, ball
class Guruh:
    def __init__(self, nom): self.nom=nom; self.st=[]
    def qoshish(self, s): self.st.append(s)
    def jami(self): return sum(s.ball for s in self.st)
    def soni(self): return len(self.st)
    def ortacha(self): return self.jami()//self.soni()
class Maktab:
    def __init__(self): self.groups=[]
    def qoshish(self, g): self.groups.append(g)
    def umumiy_ortacha(self):
        balls=[s.ball for g in self.groups for s in g.st]
        return sum(balls)//len(balls)
lines=[l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
g_count=int(lines[0]); idx=1; m=Maktab()
for _ in range(g_count):
    g=Guruh(lines[idx]); idx+=1
    t=int(lines[idx]); idx+=1
    for i in range(t):
        ism,ball=lines[idx+i].split(); g.qoshish(Talaba(ism,int(ball)))
    idx+=t
    m.qoshish(g); print(f'{g.nom}: {g.ortacha()}')
print('Umumiy:', m.umumiy_ortacha())
