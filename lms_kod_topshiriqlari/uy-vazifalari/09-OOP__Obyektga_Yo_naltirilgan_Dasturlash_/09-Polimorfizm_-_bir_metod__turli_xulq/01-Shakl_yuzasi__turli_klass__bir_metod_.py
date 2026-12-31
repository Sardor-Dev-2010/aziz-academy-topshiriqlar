import sys
class Kvadrat:
    def __init__(self, a): self.a=a
    def yuza(self): return self.a*self.a
class Doira:
    def __init__(self, r): self.r=r
    def yuza(self): return 3*self.r*self.r
t=sys.stdin.read().split()
print((Kvadrat(int(t[1])) if t[0]=='kvadrat' else Doira(int(t[1]))).yuza())
