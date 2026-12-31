import sys
class Figura:
    def maydon(self): return 0
class Kvadrat(Figura):
    def __init__(self, a): self.a=a
    def maydon(self): return self.a*self.a
class Tortburchak(Figura):
    def __init__(self, a, b): self.a, self.b = a, b
    def maydon(self): return self.a*self.b
lines=[l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
n=int(lines[0])
for i in range(n):
    p=lines[1+i].split()
    f=Kvadrat(int(p[1])) if p[0]=='kvadrat' else Tortburchak(int(p[1]),int(p[2]))
    print(f.maydon())
