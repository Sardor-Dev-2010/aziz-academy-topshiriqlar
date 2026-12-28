import sys
class Bag:
    def __init__(self): self._items = []
    def add(self, item): self._items.append(item)
    def count(self): return len(self._items)

try:
    lines = [l.strip() for l in sys.stdin.read().splitlines()]
    n = int(lines[0])
    if n < 0: raise ValueError
    names = [lines[i] for i in range(1, 1 + n)]
    new = lines[1 + n]
    if any(not x for x in names) or not new: raise ValueError
    bag = Bag()
    for x in names: bag.add(x)
    bag.add(new)
    print(bag.count())
except (ValueError, IndexError): print('BAD')
