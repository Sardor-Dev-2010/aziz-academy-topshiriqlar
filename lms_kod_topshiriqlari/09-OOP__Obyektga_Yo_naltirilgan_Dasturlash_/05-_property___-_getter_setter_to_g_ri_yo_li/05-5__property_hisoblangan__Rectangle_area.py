import sys
class Rectangle:
    def __init__(self, w, h): self._w, self._h = w, h
    @property
    def area(self): return self._w * self._h
w, h = map(int, sys.stdin.read().split())
print(Rectangle(w, h).area)
