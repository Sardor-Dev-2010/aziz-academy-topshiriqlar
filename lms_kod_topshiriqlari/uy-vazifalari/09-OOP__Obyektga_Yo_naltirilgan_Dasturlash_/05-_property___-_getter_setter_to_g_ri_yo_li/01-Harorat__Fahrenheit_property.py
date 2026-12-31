import sys
class Temperature:
    def __init__(self, c): self._celsius = c
    @property
    def fahrenheit(self): return self._celsius*9/5+32
print(f'{Temperature(float(sys.stdin.read().strip())).fahrenheit:.1f}')
