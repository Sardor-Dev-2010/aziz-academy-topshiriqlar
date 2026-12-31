import sys
from abc import ABC, abstractmethod
class Shape(ABC):
    @abstractmethod
    def area(self): pass
class Rectangle(Shape):
    def __init__(self,w,h): self.w,self.h=w,h
    def area(self): return self.w*self.h
class Square(Shape):
    def __init__(self,s): self.s=s
    def area(self): return self.s*self.s
lines=[l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
n=int(lines[0]); shapes=[]
for i in range(n):
    p=lines[1+i].split()
    shapes.append(Rectangle(int(p[1]),int(p[2])) if p[0]=='rect' else Square(int(p[1])))
print(sum(s.area() for s in shapes))
