import sys
from dataclasses import dataclass
@dataclass
class Point:
    x: int
    y: int
t = list(map(int, sys.stdin.read().split()))
print(Point(t[0], t[1]) == Point(t[2], t[3]))
