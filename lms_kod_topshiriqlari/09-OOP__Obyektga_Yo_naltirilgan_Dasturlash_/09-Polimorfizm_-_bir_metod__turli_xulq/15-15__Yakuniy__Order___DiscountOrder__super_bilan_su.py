import sys
class Order:
    def __init__(self, lines): self.lines = lines
    def subtotal(self): return sum(p * q for p, q in self.lines)
class DiscountOrder(Order):
    def __init__(self, lines, percent):
        super().__init__(lines)
        self.percent = percent
    def subtotal(self):
        s = super().subtotal()
        return int(s * (100 - self.percent) / 100)

try:
    lines = [l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
    kind = lines[0]
    n = int(lines[1])
    pairs = []
    for i in range(2, 2 + n):
        p, q = map(int, lines[i].split())
        if p < 0 or q < 0: raise ValueError
        pairs.append((p, q))
    if kind == 'BASE':
        print(Order(pairs).subtotal())
    elif kind == 'DISC':
        percent = int(lines[2 + n])
        if not (0 <= percent <= 100): raise ValueError
        print(DiscountOrder(pairs, percent).subtotal())
    else:
        raise ValueError
except (ValueError, IndexError): print('BAD')
