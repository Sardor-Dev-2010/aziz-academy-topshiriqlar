import sys
class Point:
    def __init__(self, x, y): self.x, self.y = x, y
    @classmethod
    def from_string(cls, s):
        a, b = s.split(',')
        return cls(int(a), int(b))
p = Point.from_string(sys.stdin.read().strip())
print(p.x, p.y)
