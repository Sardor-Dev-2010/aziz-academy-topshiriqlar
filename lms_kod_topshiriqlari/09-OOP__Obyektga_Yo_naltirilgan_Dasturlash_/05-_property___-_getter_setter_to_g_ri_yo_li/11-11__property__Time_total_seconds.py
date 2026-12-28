import sys
class Time:
    def __init__(self, m, s): self._m, self._s = m, s
    @property
    def total_seconds(self): return self._m * 60 + self._s
m, s = map(int, sys.stdin.read().split())
print(Time(m, s).total_seconds)
