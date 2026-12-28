import sys
class Base:
    def __init__(self, x): self.x = x
    def value(self): return self.x
class Child(Base):
    def value(self): return super().value() * 2
try:
    t = sys.stdin.read().split()
    kind, x = t[0], int(t[1])
    if kind == 'BASE': print(Base(x).value())
    elif kind == 'CHILD': print(Child(x).value())
    else: raise ValueError
except (ValueError, IndexError): print('BAD')
