import sys
class Meter:
    def __init__(self, value): self._value = value
    def plus(self, x):
        if x > 0: self._value += x
    def value(self): return self._value

try:
    t = sys.stdin.read().split()
    start, add = int(t[0]), int(t[1])
    if start < 0 or add <= 0: raise ValueError
    m = Meter(start)
    m.plus(add)
    print(m.value())
except (ValueError, IndexError): print('BAD')
