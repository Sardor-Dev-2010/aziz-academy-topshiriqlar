import sys
class Pair:
    def __init__(self, x, y):
        self.x, self.y = x, y
    def swap(self):
        self.x, self.y = self.y, self.x

try:
    t = sys.stdin.read().split()
    p = Pair(int(t[0]), int(t[1]))
    p.swap()
    print('X=' + str(p.x) + ' Y=' + str(p.y))
except (ValueError, IndexError):
    print('BAD')
