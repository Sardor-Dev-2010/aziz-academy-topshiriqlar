import sys
from dataclasses import dataclass
@dataclass
class Product:
    name: str
    price: int
    qty: int
    def total(self): return self.price * self.qty
lines = [l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
prices = [int(x) for x in lines[0].split()]
qtys = [int(x) for x in lines[1].split()]
print(sum(Product('p', prices[i], qtys[i]).total() for i in range(len(prices))))
