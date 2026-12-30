import sys
class Product:
    def __init__(self, name, price): self.name, self.price = name, price
    def __str__(self): return f'{self.name}: {self.price}'
    def __repr__(self): return f"Product(name='{self.name}', price={self.price})"
try:
    t=sys.stdin.read().split(); name, price = t[0].strip(), int(t[1])
    if not name or price < 0: raise ValueError
    p = Product(name, price)
    print(str(p)); print(repr(p))
except (ValueError, IndexError): print('BAD')
