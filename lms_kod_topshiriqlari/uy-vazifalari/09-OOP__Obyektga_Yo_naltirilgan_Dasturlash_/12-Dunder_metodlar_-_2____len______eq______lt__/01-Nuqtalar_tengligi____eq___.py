import sys
class Point:
    def __init__(self, x, y): self.x, self.y = x, y
    def __eq__(self, other): return self.x==other.x and self.y==other.y
lines=[l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
x1,y1=map(int,lines[0].split()); x2,y2=map(int,lines[1].split())
print('Teng' if Point(x1,y1)==Point(x2,y2) else 'Farq')
