import sys
class Point:
    def __init__(self, x, y): self.x, self.y = x, y
lines=[l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
x1,y1=map(int,lines[0].split()); x2,y2=map(int,lines[1].split())
p1,p2=Point(x1,y1),Point(x2,y2)
print(abs(p1.x-p2.x)+abs(p1.y-p2.y))
