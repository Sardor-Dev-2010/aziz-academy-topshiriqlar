import sys
class Mahsulot:
    def __init__(self, nom, narx): self.nom, self.narx = nom, narx
class Savat:
    def __init__(self): self.mahsulotlar=[]
    def qoshish(self, m): self.mahsulotlar.append(m)
    def jami(self): return sum(m.narx for m in self.mahsulotlar)
lines=[l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
n=int(lines[0]); s=Savat()
for i in range(n):
    nom,narx=lines[1+i].split(); m=Mahsulot(nom,int(narx)); s.qoshish(m)
    print(f'{nom} - {narx}')
print("Jami:", s.jami(), "so'm")
