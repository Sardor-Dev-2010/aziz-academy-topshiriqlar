import sys
class Mahsulot:
    def __init__(self, nom, narx): self.nom, self.narx = nom, narx
    def yakuniy_narx(self): return self.narx
class ChegirmaMahsulot(Mahsulot):
    def yakuniy_narx(self): return self.narx*90//100
lines=[l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
n=int(lines[0]); total=0
for i in range(n):
    nom,narx,belgi=lines[1+i].split()
    obj=(ChegirmaMahsulot if belgi=='ha' else Mahsulot)(nom,int(narx))
    v=obj.yakuniy_narx(); total+=v; print(f'{nom}: {v}')
print('Jami:', total)
