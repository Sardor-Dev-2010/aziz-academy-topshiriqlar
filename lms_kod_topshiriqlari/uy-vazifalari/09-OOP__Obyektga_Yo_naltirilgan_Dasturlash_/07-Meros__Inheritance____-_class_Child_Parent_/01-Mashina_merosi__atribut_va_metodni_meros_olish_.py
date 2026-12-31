import sys
class Transport:
    def __init__(self, nom, tezlik): self.nom, self.tezlik = nom, tezlik
    def malumot(self): return f'{self.nom} - {self.tezlik} km/h'
class Mashina(Transport): pass
lines=[l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
print(Mashina(lines[0], int(lines[1])).malumot())
