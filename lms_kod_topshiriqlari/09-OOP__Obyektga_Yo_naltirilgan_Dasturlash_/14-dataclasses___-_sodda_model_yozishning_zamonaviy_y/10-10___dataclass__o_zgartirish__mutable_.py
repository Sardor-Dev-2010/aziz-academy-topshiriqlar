import sys
from dataclasses import dataclass
@dataclass
class Point:
    x: int
    y: int
x, y, newx = map(int, sys.stdin.read().split())
p = Point(x, y)
p.x = newx
print(p.x, p.y)
