import sys
class Person:
    def __init__(self, first, last): self._first, self._last = first, last
    @property
    def full_name(self): return self._first + ' ' + self._last
first, last = sys.stdin.read().split()
print(Person(first, last).full_name)
