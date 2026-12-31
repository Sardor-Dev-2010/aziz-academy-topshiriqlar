import sys
class Nuqta:
    def __init__(self, x, y): self.x, self.y = x, y
    def __str__(self): return f'({self.x}, {self.y})'
    def __repr__(self): return f'Nuqta({self.x}, {self.y})'
lines=[l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
n=int(lines[0]); pts=[]
for i in range(n):
    x,y=map(int,lines[1+i].split()); pts.append(Nuqta(x,y))
print(pts)
for p in pts: print(p)
