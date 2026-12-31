import sys
class Rectangle:
    def __init__(self, w, h): self.w, self.h = w, h
w,h=map(int,sys.stdin.read().split())
r=Rectangle(w,h)
print('Yuzasi:', r.w*r.h)
