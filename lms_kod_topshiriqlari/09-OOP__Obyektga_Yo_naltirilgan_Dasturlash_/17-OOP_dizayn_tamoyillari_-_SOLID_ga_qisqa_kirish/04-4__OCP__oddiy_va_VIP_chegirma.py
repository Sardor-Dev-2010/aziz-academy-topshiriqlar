import sys
class Discount:
    def apply(self, price): return price
class VipDiscount(Discount):
    def apply(self, price): return price * 80 // 100
kind, price = sys.stdin.read().split()
print((VipDiscount() if kind == 'vip' else Discount()).apply(int(price)))
