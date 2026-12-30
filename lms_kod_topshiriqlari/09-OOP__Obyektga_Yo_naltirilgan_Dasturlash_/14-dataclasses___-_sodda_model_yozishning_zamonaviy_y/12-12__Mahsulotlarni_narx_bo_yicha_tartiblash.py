import sys
from dataclasses import dataclass
@dataclass
class Item:
    name: str
    price: int
items = [Item('x', int(p)) for p in sys.stdin.read().split()]
items.sort(key=lambda i: i.price)
print(' '.join(str(i.price) for i in items))
