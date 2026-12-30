import sys
from abc import ABC, abstractmethod
class Payment(ABC):
    @abstractmethod
    def pay(self, amount): pass
class Cash(Payment):
    def pay(self, amount): return 'Naqd: ' + str(amount)
print(Cash().pay(int(sys.stdin.read().strip())))
