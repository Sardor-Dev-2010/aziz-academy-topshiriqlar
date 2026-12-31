import sys
class Mahsulot:
    def __init__(self, nom, narx): self.nom, self.narx = nom, narx
    def __str__(self): return f"{self.nom}: {self.narx} so'm"
lines=[l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
n=int(lines[0])
for i in range(n):
    nom,narx=lines[1+i].split(); print(Mahsulot(nom,int(narx)))
