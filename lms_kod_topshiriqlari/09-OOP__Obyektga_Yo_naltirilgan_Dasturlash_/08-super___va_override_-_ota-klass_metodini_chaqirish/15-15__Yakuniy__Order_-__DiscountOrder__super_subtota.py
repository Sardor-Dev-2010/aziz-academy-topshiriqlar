import sys
class Order:
    def __init__(self, qty, price): self.qty, self.price = qty, price
    def subtotal(self): return self.qty * self.price
class DiscountOrder(Order):
    def __init__(self, qty, price, disc):
        super().__init__(qty, price)
        self.disc = disc
    def total(self):
        s = self.subtotal()
        return s - s * self.disc // 100
qty, price, disc = map(int, sys.stdin.read().split())
print(DiscountOrder(qty, price, disc).total())
