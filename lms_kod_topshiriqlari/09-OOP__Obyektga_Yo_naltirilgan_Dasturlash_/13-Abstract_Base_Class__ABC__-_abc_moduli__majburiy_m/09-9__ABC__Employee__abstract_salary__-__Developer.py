import sys
from abc import ABC, abstractmethod
class Employee(ABC):
    def __init__(self, base): self.base = base
    @abstractmethod
    def salary(self): pass
class Developer(Employee):
    def salary(self): return self.base
print(Developer(int(sys.stdin.read().strip())).salary())
