import sys
class Hujumchi:
    def __init__(self,ism,gol): self.ism,self.gol=ism,gol
    def ball(self): return self.gol*4
class Yordamchi:
    def __init__(self,ism,pas): self.ism,self.pas=ism,pas
    def ball(self): return self.pas*3
class Himoyachi:
    def __init__(self,ism,t): self.ism,self.t=ism,t
    def ball(self): return self.t*2
lines=[l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
n=int(lines[0]); players=[]
for i in range(n):
    tur,ism,val=lines[1+i].split()
    cls={'hujumchi':Hujumchi,'yordamchi':Yordamchi,'himoyachi':Himoyachi}[tur]
    players.append(cls(ism,int(val)))
for i,p in enumerate(sorted(players,key=lambda p:(-p.ball(),p.ism)),1): print(f'{i}. {p.ism} - {p.ball()}')
