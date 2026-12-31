import sys
class Point:
    def __init__(self, x, y): self.x, self.y = x, y
    def __str__(self): return f'({self.x},{self.y})'
    def __repr__(self): return f'Point(x={self.x}, y={self.y})'
try:
    t=sys.stdin.read().split()
    p=Point(int(t[0]), int(t[1]))
    print(str(p)); print(repr(p))
except (ValueError, IndexError): print('BAD')
