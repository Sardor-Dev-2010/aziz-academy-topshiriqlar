import sys
class Circle:
    def __init__(self, r):
        self.r = r
    def circumference(self):
        return int(2 * 3.14 * self.r)

try:
    r = int(sys.stdin.read().strip())
    if r <= 0: raise ValueError
    print(Circle(r).circumference())
except ValueError:
    print('BAD')
