import sys
class Vaqt:
    def __init__(self, daqiqa): self.daqiqa=daqiqa
    def __str__(self): return f'{self.daqiqa//60}s {self.daqiqa%60}m'
v=[int(x) for x in sys.stdin.read().split()]
for d in v[1:1+v[0]]: print(Vaqt(d))
print(Vaqt(sum(v[1:1+v[0]])))
