import sys
class Transport:
    def __init__(self, nom, masofa): self.nom, self.masofa = nom, masofa
    def narx(self): return self.masofa*1000
    def chek(self): return f"{self.nom}: {self.narx()} so'm"
class Taksi(Transport):
    def narx(self): return super().narx()+5000
class BiznesTaksi(Taksi):
    def narx(self): return super().narx()*2
lines=[l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
n=int(lines[0]); total=0
for i in range(n):
    tur,nom,masofa=lines[1+i].split()
    cls={'oddiy':Transport,'taksi':Taksi,'biznes':BiznesTaksi}[tur]
    obj=cls(nom,int(masofa))
    print(obj.chek()); total+=obj.narx()
print("Jami:", total, "so'm")
