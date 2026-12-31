import sys
class Mahsulot:
    def __init__(self, nom, narx, soni): self.nom, self.narx, self.soni = nom, narx, soni
    def summa(self): return self.narx*self.soni
class Buyurtma:
    def __init__(self): self.items=[]
    def qoshish(self, m): self.items.append(m)
    def jami(self): return sum(m.summa() for m in self.items)
lines=[l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
n=int(lines[0]); b=Buyurtma()
for i in range(n):
    nom,narx,soni=lines[1+i].split()
    m=Mahsulot(nom,int(narx),int(soni)); b.qoshish(m); print(f'{nom}: {m.summa()}')
print('Jami:', b.jami())
