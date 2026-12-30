import sys
class Discount:
    def apply(self, price): return price
class VipDiscount(Discount):
    def apply(self, price): return max(0, super().apply(price) - 10)

try:
    t = sys.stdin.read().split()
    kind, price = t[0], int(t[1])
    if price < 0: raise ValueError
    print({'BASE': Discount, 'VIP': VipDiscount}[kind]().apply(price))
except (ValueError, IndexError, KeyError): print('BAD')
