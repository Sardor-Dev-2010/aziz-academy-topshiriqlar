import sys
class Date:
    def __init__(self, day, month, year): self.day, self.month, self.year = day, month, year
    @classmethod
    def from_string(cls, s):
        d,m,y=s.split('.')
        return cls(d,m,y)
    def iso(self): return f'{self.year}-{self.month}-{self.day}'
print(Date.from_string(sys.stdin.read().strip()).iso())
