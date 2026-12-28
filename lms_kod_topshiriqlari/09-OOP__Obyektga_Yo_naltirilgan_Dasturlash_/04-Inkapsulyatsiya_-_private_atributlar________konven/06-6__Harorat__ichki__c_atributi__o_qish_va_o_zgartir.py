import sys
class Temperature:
    def __init__(self, c): self._c = c
    @property
    def celsius(self): return self._c
    @celsius.setter
    def celsius(self, v): self._c = v

try:
    t = sys.stdin.read().split()
    c1, c2 = int(t[0]), int(t[1])
    temp = Temperature(c1)
    temp.celsius = c2
    print('C=' + str(temp.celsius))
except (ValueError, IndexError): print('BAD')
