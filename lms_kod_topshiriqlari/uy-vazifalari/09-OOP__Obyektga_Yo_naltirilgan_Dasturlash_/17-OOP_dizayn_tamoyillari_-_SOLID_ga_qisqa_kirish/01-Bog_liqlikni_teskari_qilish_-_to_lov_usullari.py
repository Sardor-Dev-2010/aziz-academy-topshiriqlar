import sys
class Tolov:
    def tolash(self, summa): pass
class Naqd(Tolov):
    def tolash(self, summa): return f"Naqd orqali {summa} so'm to'landi"
class Karta(Tolov):
    def tolash(self, summa): return f"Karta orqali {summa} so'm to'landi"
u,summa=sys.stdin.read().split()
print({'naqd':Naqd,'karta':Karta}[u]().tolash(int(summa)))
