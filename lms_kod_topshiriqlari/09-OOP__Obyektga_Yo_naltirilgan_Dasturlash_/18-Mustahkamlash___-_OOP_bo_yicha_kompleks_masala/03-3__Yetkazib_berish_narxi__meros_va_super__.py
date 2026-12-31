import sys
class ShippingBase:
    def price(self, weight): return 1000 + 200 * weight
class ShippingExpress(ShippingBase):
    def price(self, weight): return super().price(weight) + 500
try:
    lines=[l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
    kind, w = lines[0], int(lines[1])
    if w < 0: raise ValueError
    obj = {'BASE': ShippingBase, 'EXPRESS': ShippingExpress}[kind]()
    print(obj.price(w))
except (ValueError, IndexError, KeyError): print('BAD')
