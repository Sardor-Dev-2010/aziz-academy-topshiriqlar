import sys
from abc import ABC, abstractmethod
class Payment(ABC):
    @abstractmethod
    def fee(self, amount): pass
    def total(self, amount): return amount + self.fee(amount)
class Card(Payment):
    def fee(self, amount): return amount*2//100
class Cash(Payment):
    def fee(self, amount): return 0
u,amount=sys.stdin.read().split()
print({'card':Card,'cash':Cash}[u]().total(int(amount)))
