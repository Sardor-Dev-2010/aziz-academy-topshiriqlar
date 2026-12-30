import sys
from dataclasses import dataclass
@dataclass
class Point:
    x: int
    y: int
x, y = map(int, sys.stdin.read().split())
p = Point(x, y)
print(p.x, p.y)
