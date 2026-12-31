import sys
class Person:
    def __init__(self, first, last): self._first, self._last = first, last
    @property
    def full_name(self): return f'{self._first} {self._last}'
    @full_name.setter
    def full_name(self, value): self._first, self._last = value.split()
lines=[l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
p=Person(lines[0], lines[1]); p.full_name=lines[2]
print(p.full_name)
