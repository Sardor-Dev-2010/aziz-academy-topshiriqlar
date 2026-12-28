import sys
class OrderLine:
    def __init__(self, name, price, qty):
        self.name, self.price, self.qty = name, price, qty
    def total(self):
        return self.price * self.qty

class Invoice:
    def __init__(self, lines):
        self.lines = lines
    def subtotal(self):
        return sum(l.total() for l in self.lines)

try:
    lines = sys.stdin.read().splitlines()
    n = int(lines[0].strip())
    if n < 0: raise ValueError
    order = []
    for i in range(1, 1 + n):
        p = lines[i].split()
        name, price, qty = p[0], int(p[1]), int(p[2])
        if not name.strip() or price < 0 or qty < 0: raise ValueError
        order.append(OrderLine(name, price, qty))
    print('SUBTOTAL=' + str(Invoice(order).subtotal()))
except (ValueError, IndexError):
    print('BAD')
