import sys
class Point:
    def __init__(self, x, y):
        self.x, self.y = x, y

try:
    t = sys.stdin.read().split()
    p = Point(int(t[0]), int(t[1]))
    print('X=' + str(p.x) + ' Y=' + str(p.y))
except (ValueError, IndexError):
    print('BAD')
