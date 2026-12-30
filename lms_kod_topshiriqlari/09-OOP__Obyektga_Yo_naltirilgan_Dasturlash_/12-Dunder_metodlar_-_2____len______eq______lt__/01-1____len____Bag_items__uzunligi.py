import sys
class Bag:
    def __init__(self, items): self.items = items
    def __len__(self): return len(self.items)
try:
    t=sys.stdin.read().split(); n=int(t[0])
    items=t[1:1+n]
    if n<0 or len(items)!=n: raise ValueError
    print(len(Bag(items)))
except (ValueError, IndexError): print('BAD')
