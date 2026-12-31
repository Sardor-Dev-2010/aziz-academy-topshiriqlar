import sys
class Chegirma:
    def qollash(self, narx): return narx
class FoizChegirma(Chegirma):
    def __init__(self, foiz): self.foiz=foiz
    def qollash(self, narx): return narx - narx*self.foiz//100
class SummaChegirma(Chegirma):
    def __init__(self, summa): self.summa=summa
    def qollash(self, narx): return narx - self.summa
lines=[l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
tur,narx,val=lines[0],int(lines[1]),int(lines[2])
print((FoizChegirma(val) if tur=='foiz' else SummaChegirma(val)).qollash(narx))
