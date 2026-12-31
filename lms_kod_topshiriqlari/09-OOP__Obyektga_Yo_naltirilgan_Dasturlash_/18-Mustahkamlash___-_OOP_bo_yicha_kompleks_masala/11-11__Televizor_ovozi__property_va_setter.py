import sys
class Televizor:
    def __init__(self): self._ovoz = 0
    @property
    def ovoz(self): return self._ovoz
    @ovoz.setter
    def ovoz(self, v):
        if 0 <= v <= 100: self._ovoz = v
t=Televizor()
t.ovoz = int(sys.stdin.readline().strip())
n=int(sys.stdin.readline().strip())
for _ in range(n): t.ovoz = int(sys.stdin.readline().strip())
print('Ovoz:', t.ovoz)
