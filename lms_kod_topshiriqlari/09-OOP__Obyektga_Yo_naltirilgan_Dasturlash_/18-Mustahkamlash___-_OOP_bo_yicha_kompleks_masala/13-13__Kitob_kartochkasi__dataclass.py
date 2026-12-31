import sys
from dataclasses import dataclass
@dataclass
class Kitob:
    nom: str
    muallif: str
    sahifa: int
    def qalinmi(self): return self.sahifa > 300
nom, muallif, sahifa = sys.stdin.read().split()
k=Kitob(nom, muallif, int(sahifa))
print(k)
print('Qalin' if k.qalinmi() else 'Yupqa')
