import sys
class Price:
    def __init__(self, price): self.price = price
    def total(self): return self.price
class StudentPrice(Price):
    def total(self): return int(super().total() * 0.8)

try:
    t = sys.stdin.read().split()
    kind, price = t[0], int(t[1])
    if price < 0: raise ValueError
    print({'BASE': Price, 'STUDENT': StudentPrice}[kind](price).total())
except (ValueError, IndexError, KeyError): print('BAD')
