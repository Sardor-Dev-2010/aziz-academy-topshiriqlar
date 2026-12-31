import sys
class Hayvon:
    def __init__(self, nom): self.nom=nom
    def tovush(self): return "noma'lum"
class It(Hayvon):
    def tovush(self): return 'Vov'
d=It(sys.stdin.read().strip())
print(f'{d.nom}: {d.tovush()}')
