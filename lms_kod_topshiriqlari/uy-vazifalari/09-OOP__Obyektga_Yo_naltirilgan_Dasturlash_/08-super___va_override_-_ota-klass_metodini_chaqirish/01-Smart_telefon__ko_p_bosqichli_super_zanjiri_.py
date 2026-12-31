import sys
class Qurilma:
    def __init__(self, narx): self.narx=narx
    def tavsif(self): return f'Narx: {self.narx}'
class Telefon(Qurilma):
    def tavsif(self): return super().tavsif()+', Telefon'
class SmartTelefon(Telefon):
    def tavsif(self): return super().tavsif()+', Smart'
print(SmartTelefon(int(sys.stdin.read().strip())).tavsif())
