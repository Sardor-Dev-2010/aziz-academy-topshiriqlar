import sys
class Rectangle:
    def __init__(self, w, h): self.w, self.h = w, h
    def __repr__(self): return f'Rectangle(w={self.w}, h={self.h})'
try:
    t=sys.stdin.read().split(); w, h = int(t[0]), int(t[1])
    if w <= 0 or h <= 0: raise ValueError
    print(repr(Rectangle(w, h)))
except (ValueError, IndexError): print('BAD')
