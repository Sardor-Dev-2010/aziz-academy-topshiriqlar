import sys
class Price:
    def __init__(self, qty, price): self.qty, self.price = qty, price
    def total(self): return self.qty * self.price
class DiscountPrice(Price):
    def total(self): return super().total() * 90 // 100
qty, price = map(int, sys.stdin.read().split())
print(DiscountPrice(qty, price).total())
