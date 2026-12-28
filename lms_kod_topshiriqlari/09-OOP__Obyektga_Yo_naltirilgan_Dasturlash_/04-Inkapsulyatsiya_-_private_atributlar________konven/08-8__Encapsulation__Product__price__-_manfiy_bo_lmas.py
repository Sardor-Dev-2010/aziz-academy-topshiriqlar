import sys
class Product:
    def __init__(self, price): self._price = price
    def set_price(self, x):
        if x >= 0: self._price = x
    def get_price(self): return self._price

try:
    t = sys.stdin.read().split()
    p, np = int(t[0]), int(t[1])
    if p < 0 or np < 0: raise ValueError
    prod = Product(p)
    prod.set_price(np)
    print('PRICE=' + str(prod.get_price()))
except (ValueError, IndexError): print('BAD')
