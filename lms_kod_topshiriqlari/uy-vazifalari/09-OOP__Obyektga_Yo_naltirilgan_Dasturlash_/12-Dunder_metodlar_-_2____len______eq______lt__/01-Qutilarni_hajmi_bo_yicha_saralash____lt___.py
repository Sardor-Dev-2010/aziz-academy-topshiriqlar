import sys
class Box:
    def __init__(self, name, volume): self.name, self.volume = name, volume
    def __lt__(self, other): return self.volume < other.volume
lines=[l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
n=int(lines[0]); boxes=[]
for i in range(n):
    name,vol=lines[1+i].split(); boxes.append(Box(name,int(vol)))
for b in sorted(boxes): print(b.name)
