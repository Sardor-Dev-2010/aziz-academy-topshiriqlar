import sys
class Rectangle:
    def __init__(self, w, h): self.w, self.h = w, h
    def area(self): return self.w*self.h
w,h=map(int,sys.stdin.read().split())
print(Rectangle(w,h).area())
