import sys
from dataclasses import dataclass
@dataclass
class Product:
    name: str
    price: int
    qty: int
    def total(self): return self.price*self.qty
name,p,q=sys.stdin.read().split()
print(Product(name,int(p),int(q)).total())
