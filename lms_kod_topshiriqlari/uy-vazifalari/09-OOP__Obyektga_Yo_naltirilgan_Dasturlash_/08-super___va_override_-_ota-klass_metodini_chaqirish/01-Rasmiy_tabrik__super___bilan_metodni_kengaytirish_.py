import sys
class Tabrik:
    def __init__(self, ism): self.ism=ism
    def matn(self): return f'Assalomu alaykum, {self.ism}'
class RasmiyTabrik(Tabrik):
    def matn(self): return super().matn()+'!'
print(RasmiyTabrik(sys.stdin.read().strip()).matn())
