import sys
class Rectangle:
    def __init__(self, w, h):
        self.w, self.h = w, h
    def area(self):
        return self.w * self.h
    def perimeter(self):
        return 2 * (self.w + self.h)

try:
    t = sys.stdin.read().split()
    w, h = int(t[0]), int(t[1])
    if w <= 0 or h <= 0: raise ValueError
    r = Rectangle(w, h)
    print('A=' + str(r.area()))
    print('P=' + str(r.perimeter()))
except (ValueError, IndexError):
    print('BAD')
