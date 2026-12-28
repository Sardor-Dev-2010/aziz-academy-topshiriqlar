import sys
class Circle:
    def __init__(self, r): self._r = r
    @property
    def diameter(self): return 2 * self._r
print(Circle(int(sys.stdin.read().strip())).diameter)
