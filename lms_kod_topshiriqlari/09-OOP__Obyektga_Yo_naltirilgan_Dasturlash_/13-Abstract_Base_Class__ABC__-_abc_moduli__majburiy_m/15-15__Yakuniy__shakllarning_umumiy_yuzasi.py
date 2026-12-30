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
lines = [l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
n = int(lines[0])
total = 0
for i in range(1, 1 + n):
    p = lines[i].split()
    obj = Square(int(p[1])) if p[0] == 'kv' else Rectangle(int(p[1]), int(p[2]))
    total += obj.area()
print(total)
