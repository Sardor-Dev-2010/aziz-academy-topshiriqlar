import sys
class Date:
    def __init__(self, y, m, d): self.y, self.m, self.d = y, m, d
    @classmethod
    def from_iso(cls, s):
        y, m, d = s.split('-')
        return cls(y, m, d)
    def show(self): return self.d + '.' + self.m + '.' + self.y
print(Date.from_iso(sys.stdin.read().strip()).show())
