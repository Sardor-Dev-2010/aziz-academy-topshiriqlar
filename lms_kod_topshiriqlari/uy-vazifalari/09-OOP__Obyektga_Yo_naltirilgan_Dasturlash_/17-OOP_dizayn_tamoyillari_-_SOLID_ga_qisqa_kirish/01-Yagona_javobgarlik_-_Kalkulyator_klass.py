import sys
class Kalkulyator:
    def qoshish(self, a, b): return a+b
a,b=map(int,sys.stdin.read().split())
print(Kalkulyator().qoshish(a,b))
