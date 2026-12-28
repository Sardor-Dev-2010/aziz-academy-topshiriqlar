import sys
class Product:
    def __init__(self, name, price, qty):
        self.name, self.price, self.qty = name, price, qty
    def total(self):
        return self.price * self.qty

try:
    t = sys.stdin.read().split()
    name, price, qty = t[0], int(t[1]), int(t[2])
    if not name.strip() or price < 0 or qty < 0: raise ValueError
    print(Product(name, price, qty).total())
except (ValueError, IndexError):
    print('BAD')
