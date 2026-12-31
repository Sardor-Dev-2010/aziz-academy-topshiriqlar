import sys
class Calculator:
    def add(self, a, b): return a + b
a, b = map(int, sys.stdin.read().split())
print(Calculator().add(a, b))
