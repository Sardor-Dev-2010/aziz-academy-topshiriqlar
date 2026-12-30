import sys
class Fraction:
    def __init__(self, a, b): self.a, self.b = a, b
    def __str__(self): return f'{self.a}/{self.b}'
try:
    t=sys.stdin.read().split(); a, b = int(t[0]), int(t[1])
    if b == 0: raise ValueError
    print(str(Fraction(a, b)))
except (ValueError, IndexError): print('BAD')
