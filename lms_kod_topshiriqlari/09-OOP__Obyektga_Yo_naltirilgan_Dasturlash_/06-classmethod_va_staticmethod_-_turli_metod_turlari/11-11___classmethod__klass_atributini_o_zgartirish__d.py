import sys
class Shop:
    discount = 0
    def __init__(self, price): self.price = price
    @classmethod
    def set_discount(cls, d): cls.discount = d
    def final(self): return self.price - self.price * Shop.discount // 100
d, price = map(int, sys.stdin.read().split())
Shop.set_discount(d)
print(Shop(price).final())
