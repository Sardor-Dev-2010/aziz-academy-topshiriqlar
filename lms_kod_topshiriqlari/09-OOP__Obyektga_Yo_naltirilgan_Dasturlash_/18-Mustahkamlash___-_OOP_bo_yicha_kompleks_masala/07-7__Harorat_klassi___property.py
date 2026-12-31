import sys
class Harorat:
    def __init__(self, selsiy): self.selsiy = selsiy
    @property
    def kelvin(self): return self.selsiy + 273
    @property
    def holat(self):
        if self.selsiy < 10: return 'Sovuq'
        if self.selsiy <= 24: return 'Iliq'
        return 'Issiq'
h=Harorat(int(sys.stdin.read().strip()))
print('Kelvin:', h.kelvin)
print('Holat:', h.holat)
