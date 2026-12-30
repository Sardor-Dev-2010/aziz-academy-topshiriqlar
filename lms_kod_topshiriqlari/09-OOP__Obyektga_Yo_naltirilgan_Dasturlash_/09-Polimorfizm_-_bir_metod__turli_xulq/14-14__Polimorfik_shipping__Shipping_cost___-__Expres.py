import sys
class Shipping:
    def cost(self, weight): return weight * 10
class ExpressShipping(Shipping):
    def cost(self, weight): return super().cost(weight) + 50

try:
    t = sys.stdin.read().split()
    kind, weight = t[0], int(t[1])
    if weight <= 0: raise ValueError
    print({'BASE': Shipping, 'EXP': ExpressShipping}[kind]().cost(weight))
except (ValueError, IndexError, KeyError): print('BAD')
