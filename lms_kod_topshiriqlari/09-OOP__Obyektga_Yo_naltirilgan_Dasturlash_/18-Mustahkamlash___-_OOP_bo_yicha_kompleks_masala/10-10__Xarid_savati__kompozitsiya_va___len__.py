import sys
class Mahsulot:
    def __init__(self, nom, narx, soni): self.nom, self.narx, self.soni = nom, narx, soni
    def jami(self): return self.narx * self.soni
class Savat:
    def __init__(self): self.items = []
    def qosh(self, m): self.items.append(m)
    def __len__(self): return len(self.items)
    def jami(self): return sum(m.jami() for m in self.items)
lines=[l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
n=int(lines[0])
s=Savat()
for i in range(1, 1+n):
    nom, narx, soni = lines[i].split()
    s.qosh(Mahsulot(nom, int(narx), int(soni)))
print('Mahsulotlar:', len(s))
print('Jami:', s.jami())
