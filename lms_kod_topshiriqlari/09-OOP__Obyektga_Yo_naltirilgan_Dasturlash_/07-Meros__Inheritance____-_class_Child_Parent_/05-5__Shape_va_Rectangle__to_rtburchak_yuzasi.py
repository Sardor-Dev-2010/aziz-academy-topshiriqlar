import sys
class Shape:
    def area(self): raise NotImplementedError
class Rectangle(Shape):
    def __init__(self, w, h): self.w, self.h = w, h
    def area(self): return self.w * self.h
try:
    t = sys.stdin.read().split()
    w, h = int(t[0]), int(t[1])
    if w <= 0 or h <= 0: raise ValueError
    print(Rectangle(w, h).area())
except (ValueError, IndexError): print('BAD')
