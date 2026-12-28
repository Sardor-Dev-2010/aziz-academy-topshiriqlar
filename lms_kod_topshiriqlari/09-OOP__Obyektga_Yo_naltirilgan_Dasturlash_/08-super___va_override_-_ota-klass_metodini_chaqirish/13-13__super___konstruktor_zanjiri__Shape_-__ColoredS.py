import sys
class Shape:
    def __init__(self, side): self.side = side
class ColoredShape(Shape):
    def __init__(self, color, side):
        super().__init__(side)
        self.color = color
    def info(self): return self.color + ' ' + str(self.side) + 'x' + str(self.side)
color, side = sys.stdin.read().split()
print(ColoredShape(color, int(side)).info())
