import sys
class Manzil:
    def __init__(self, shahar): self.shahar=shahar
class Talaba:
    def __init__(self, ism, manzil): self.ism, self.manzil = ism, manzil
    def malumot(self): return f'{self.ism} - {self.manzil.shahar}'
lines=[l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
print(Talaba(lines[0], Manzil(lines[1])).malumot())
