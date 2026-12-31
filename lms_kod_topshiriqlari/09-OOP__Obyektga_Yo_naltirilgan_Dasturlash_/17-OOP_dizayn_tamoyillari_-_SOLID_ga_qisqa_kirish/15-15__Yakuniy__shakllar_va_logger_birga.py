import sys
from abc import ABC, abstractmethod
class Shape(ABC):
    @abstractmethod
    def area(self): pass
class Square(Shape):
    def __init__(self, s): self.s = s
    def area(self): return self.s * self.s
class Rectangle(Shape):
    def __init__(self, w, h): self.w, self.h = w, h
    def area(self): return self.w * self.h
class Logger(ABC):
    @abstractmethod
    def log(self, value): pass
class ConsoleLogger(Logger):
    def log(self, value): return f'Yuza = {value}'
t = sys.stdin.read().split()
sh = Square(int(t[1])) if t[0] == 'kv' else Rectangle(int(t[1]), int(t[2]))
print(ConsoleLogger().log(sh.area()))
