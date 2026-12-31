import sys
class Mashina:
    def __init__(self, nom, tezlik=0): self.nom, self.tezlik = nom, tezlik
    def tezlat(self, q): self.tezlik += q
    def sekinlat(self, q): self.tezlik = max(0, self.tezlik - q)
    def __str__(self): return f'{self.nom}: {self.tezlik} km/soat'
lines=[l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
m=Mashina(lines[0])
n=int(lines[1])
for i in range(2, 2+n):
    cmd, q = lines[i].split()
    if cmd=='tezlat': m.tezlat(int(q))
    else: m.sekinlat(int(q))
print(m)
