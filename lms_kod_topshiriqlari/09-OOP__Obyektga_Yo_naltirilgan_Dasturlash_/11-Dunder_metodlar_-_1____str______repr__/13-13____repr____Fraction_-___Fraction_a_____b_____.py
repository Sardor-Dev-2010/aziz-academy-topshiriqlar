import sys
class Fraction:
    def __init__(self, a, b): self.a, self.b = a, b
    def __repr__(self): return f'Fraction(a={self.a}, b={self.b})'
try:
    t=sys.stdin.read().split(); a, b = int(t[0]), int(t[1])
    if b == 0: raise ValueError
    print(repr(Fraction(a, b)))
except (ValueError, IndexError): print('BAD')
