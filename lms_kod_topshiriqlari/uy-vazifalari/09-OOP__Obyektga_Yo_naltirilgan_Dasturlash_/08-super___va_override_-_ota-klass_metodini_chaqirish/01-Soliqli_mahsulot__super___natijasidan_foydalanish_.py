import sys
class Mahsulot:
    def __init__(self, nom, narx): self.nom, self.narx = nom, narx
    def narxi(self): return self.narx
class SoliqliMahsulot(Mahsulot):
    def __init__(self, nom, narx, soliq):
        super().__init__(nom, narx); self.soliq=soliq
    def narxi(self):
        asos=super().narxi()
        return asos+asos*self.soliq//100
lines=[l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
n=int(lines[0])
for i in range(n):
    nom,narx,soliq=lines[1+i].split()
    print(f'{nom}: {SoliqliMahsulot(nom,int(narx),int(soliq)).narxi()}')
