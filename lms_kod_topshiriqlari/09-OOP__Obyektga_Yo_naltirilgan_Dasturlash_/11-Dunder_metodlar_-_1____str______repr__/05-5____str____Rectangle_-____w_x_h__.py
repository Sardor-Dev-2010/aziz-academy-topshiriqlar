import sys
class Rectangle:
    def __init__(self, w, h): self.w, self.h = w, h
    def __str__(self): return f'{self.w}x{self.h}'
try:
    t=sys.stdin.read().split(); w, h = int(t[0]), int(t[1])
    if w <= 0 or h <= 0: raise ValueError
    print(str(Rectangle(w, h)))
except (ValueError, IndexError): print('BAD')
