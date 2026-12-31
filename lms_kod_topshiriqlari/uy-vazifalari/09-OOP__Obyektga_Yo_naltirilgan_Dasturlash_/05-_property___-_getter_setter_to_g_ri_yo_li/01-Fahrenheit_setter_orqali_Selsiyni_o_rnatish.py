import sys
class Temperature:
    def __init__(self): self._celsius=0
    @property
    def celsius(self): return self._celsius
    @property
    def fahrenheit(self): return self._celsius*9/5+32
    @fahrenheit.setter
    def fahrenheit(self, value): self._celsius=(value-32)*5/9
t=Temperature(); t.fahrenheit=float(sys.stdin.read().strip())
print(f'{t.celsius:.1f}')
