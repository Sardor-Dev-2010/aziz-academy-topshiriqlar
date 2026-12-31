import sys
class Temperature:
    def __init__(self, celsius): self.celsius=celsius
    @classmethod
    def from_fahrenheit(cls, f): return cls((f-32)*5/9)
t=Temperature.from_fahrenheit(float(sys.stdin.read().strip()))
print(f'{t.celsius:.1f}')
