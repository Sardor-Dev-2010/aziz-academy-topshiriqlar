import sys, math
class Circle:
    def __init__(self, r): self._radius = r
    @property
    def area(self): return math.pi*self._radius**2
print(f'{Circle(int(sys.stdin.read().strip())).area:.2f}')
