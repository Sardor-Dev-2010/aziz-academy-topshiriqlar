import sys
class Calc:
    def total(self, a, b): return a + b
class Formatter:
    def money(self, x): return f"{x} so'm"
a, b = map(int, sys.stdin.read().split())
print(Formatter().money(Calc().total(a, b)))
