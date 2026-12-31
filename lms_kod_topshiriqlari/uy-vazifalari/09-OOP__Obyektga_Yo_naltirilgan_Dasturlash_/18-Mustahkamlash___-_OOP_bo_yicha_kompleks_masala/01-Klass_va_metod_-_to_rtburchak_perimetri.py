import sys
class Tortburchak:
    def __init__(self, a, b): self.a, self.b = a, b
    def perimetr(self): return 2*(self.a+self.b)
a,b=map(int,sys.stdin.read().split())
print(Tortburchak(a,b).perimetr())
