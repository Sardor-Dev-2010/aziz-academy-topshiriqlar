import sys
from abc import ABC, abstractmethod
class Shape(ABC):
    @abstractmethod
    def area(self): pass
    def describe(self): return 'Yuza: ' + str(self.area())
class Square(Shape):
    def __init__(self, s): self.s = s
    def area(self): return self.s * self.s
print(Square(int(sys.stdin.read().strip())).describe())
