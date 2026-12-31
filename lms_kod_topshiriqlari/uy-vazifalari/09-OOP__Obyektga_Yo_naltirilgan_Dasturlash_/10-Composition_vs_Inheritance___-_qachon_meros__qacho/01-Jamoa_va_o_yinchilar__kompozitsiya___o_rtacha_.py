import sys
class Oyinchi:
    def __init__(self, ism, ball): self.ism, self.ball = ism, ball
class Jamoa:
    def __init__(self, nom): self.nom=nom; self.players=[]
    def qoshish(self, o): self.players.append(o)
    def jami_ball(self): return sum(p.ball for p in self.players)
    def ortacha(self): return self.jami_ball()//len(self.players)
lines=[l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
j=Jamoa(lines[0]); n=int(lines[1])
for i in range(n):
    ism,ball=lines[2+i].split(); j.qoshish(Oyinchi(ism,int(ball)))
print(f'{j.nom}: jami {j.jami_ball()}, ortacha {j.ortacha()}')
