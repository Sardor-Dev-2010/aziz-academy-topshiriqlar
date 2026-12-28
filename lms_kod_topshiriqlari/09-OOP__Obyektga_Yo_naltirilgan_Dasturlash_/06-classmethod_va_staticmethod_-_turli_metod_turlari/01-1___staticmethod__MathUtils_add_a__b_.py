import sys
class MathUtils:
    @staticmethod
    def add(a, b): return a + b
a, b = map(int, sys.stdin.read().split())
print(MathUtils.add(a, b))
