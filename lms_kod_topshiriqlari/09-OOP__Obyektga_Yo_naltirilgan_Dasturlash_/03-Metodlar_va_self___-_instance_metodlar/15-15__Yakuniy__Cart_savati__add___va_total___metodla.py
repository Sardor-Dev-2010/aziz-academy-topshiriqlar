import sys
class Cart:
    def __init__(self):
        self.items = {}
    def add(self, name, price, qty):
        if name in self.items:
            if self.items[name][0] != price: raise ValueError
            self.items[name][1] += qty
        else:
            self.items[name] = [price, qty]
    def total(self):
        return sum(price * qty for price, qty in self.items.values())

try:
    lines = [l.strip() for l in sys.stdin.read().splitlines()]
    q = int(lines[0])
    if q < 0 or len(lines) < 1 + q: raise ValueError
    cart = Cart()
    totals = []
    for i in range(1, 1 + q):
        parts = lines[i].split()
        if not parts: raise ValueError
        if parts[0] == 'TOTAL':
            if len(parts) != 1: raise ValueError
            totals.append(str(cart.total()))
        elif parts[0] == 'ADD':
            if len(parts) != 4: raise ValueError
            name, price, qty = parts[1], int(parts[2]), int(parts[3])
            if not name or price < 0 or qty <= 0: raise ValueError
            cart.add(name, price, qty)
        else:
            raise ValueError
    print('\n'.join(totals))
except (ValueError, IndexError):
    print('BAD')
