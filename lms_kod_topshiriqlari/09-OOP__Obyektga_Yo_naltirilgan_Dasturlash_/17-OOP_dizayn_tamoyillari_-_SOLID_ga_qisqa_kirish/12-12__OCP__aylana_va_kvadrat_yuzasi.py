import sys
class Shape:
    def area(self): return 0
class Circle(Shape):
    def __init__(self, r): self.r = r
    def area(self): return round(3.14 * self.r * self.r, 2)
class Square(Shape):
    def __init__(self, s): self.s = s
    def area(self): return self.s * self.s
t = sys.stdin.read().split()
obj = Circle(int(t[1])) if t[0] == 'circ' else Square(int(t[1]))
print(obj.area())
