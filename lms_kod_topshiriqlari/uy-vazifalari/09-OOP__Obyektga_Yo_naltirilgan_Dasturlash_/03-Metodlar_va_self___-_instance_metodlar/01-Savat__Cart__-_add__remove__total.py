import sys
class Cart:
    def __init__(self): self.items=[]
    def add(self, name, price): self.items.append([name, price])
    def remove(self, name):
        for i,(n,p) in enumerate(self.items):
            if n==name: self.items.pop(i); return
    def total(self): return sum(p for n,p in self.items)
c=Cart()
for line in sys.stdin.read().splitlines():
    line=line.strip()
    if line=='STOP': break
    p=line.split()
    if p[0]=='add': c.add(p[1], int(p[2]))
    elif p[0]=='remove': c.remove(p[1])
    else: print(c.total())
print(c.total())
