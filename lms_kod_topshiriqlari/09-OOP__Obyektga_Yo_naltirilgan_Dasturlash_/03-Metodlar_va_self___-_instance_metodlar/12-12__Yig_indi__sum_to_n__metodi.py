import sys
class RangeSum:
    def __init__(self, base):
        self.base = base
    def sum_to(self, n):
        return self.base + sum(range(1, n + 1))

try:
    t = sys.stdin.read().split()
    base, n = int(t[0]), int(t[1])
    if n < 0: raise ValueError
    print(RangeSum(base).sum_to(n))
except (ValueError, IndexError):
    print('BAD')
