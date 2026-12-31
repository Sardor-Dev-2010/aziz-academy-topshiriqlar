import sys
from dataclasses import dataclass
@dataclass
class Point:
    x: int
    y: int
l=sys.stdin.read().split()
print('Teng' if Point(int(l[0]),int(l[1]))==Point(int(l[2]),int(l[3])) else 'Farq')
