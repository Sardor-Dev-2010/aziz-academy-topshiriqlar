import sys
from abc import ABC, abstractmethod
class Tolov(ABC):
    @abstractmethod
    def jami(self, summa): pass
class Naqd(Tolov):
    def jami(self, summa): return summa
class Karta(Tolov):
    def jami(self, summa): return summa + summa // 100
class Muddatli(Tolov):
    def jami(self, summa): return summa + summa // 10
kind, summa = sys.stdin.read().split()
obj = {'naqd': Naqd, 'karta': Karta, 'muddatli': Muddatli}[kind]()
print("To'lov:", obj.jami(int(summa)))
