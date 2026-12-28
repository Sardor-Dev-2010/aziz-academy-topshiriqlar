import sys
class BaseList:
    def __init__(self, items): self._items = items
class SumList(BaseList):
    def total(self): return sum(self._items)
try:
    t = sys.stdin.read().split()
    n = int(t[0])
    nums = [int(x) for x in t[1:1+n]]
    if n < 0 or len(nums) != n: raise ValueError
    print(SumList(nums).total())
except (ValueError, IndexError): print('BAD')
