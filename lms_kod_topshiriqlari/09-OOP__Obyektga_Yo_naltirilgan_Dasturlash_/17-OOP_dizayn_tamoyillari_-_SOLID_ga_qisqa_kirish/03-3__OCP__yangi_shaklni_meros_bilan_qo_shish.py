import sys
class Shape:
    def area(self): return 0
class Square(Shape):
    def __init__(self, s): self.s = s
    def area(self): return self.s * self.s
class Triangle(Shape):
    def __init__(self, b, h): self.b, self.h = b, h
    def area(self): return self.b * self.h // 2
t = sys.stdin.read().split()
obj = Square(int(t[1])) if t[0] == 'kv' else Triangle(int(t[1]), int(t[2]))
print(obj.area())
