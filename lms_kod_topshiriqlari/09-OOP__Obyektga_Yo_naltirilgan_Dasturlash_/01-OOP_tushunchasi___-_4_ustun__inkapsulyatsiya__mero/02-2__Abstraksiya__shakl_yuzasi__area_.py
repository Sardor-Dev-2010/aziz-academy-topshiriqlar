class Rectangle:
    def __init__(self, w, h):
        self.w = w
        self.h = h
    def area(self):
        return self.w * self.h

class Circle:
    def __init__(self, r):
        self.r = r
    def area(self):
        return int(3.14 * self.r * self.r)

kind = input().strip()
try:
    a = int(input())
    b = int(input())
except ValueError:
    a = None
    b = None
if a is None or b is None:
    print('BAD')
elif kind == 'RECT':
    if a > 0 and b > 0:
        print(Rectangle(a, b).area())
    else:
        print('BAD')
elif kind == 'CIRCLE':
    if a > 0:
        print(Circle(a).area())
    else:
        print('BAD')
else:
    print('BAD')
