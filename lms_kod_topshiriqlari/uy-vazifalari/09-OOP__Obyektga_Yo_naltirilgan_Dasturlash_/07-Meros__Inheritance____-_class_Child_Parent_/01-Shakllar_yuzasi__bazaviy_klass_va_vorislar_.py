import sys
class Shakl:
    def yuza(self): return 0
class Kvadrat(Shakl):
    def __init__(self, a): self.a=a
    def yuza(self): return self.a*self.a
class Togri(Shakl):
    def __init__(self, a, b): self.a, self.b = a, b
    def yuza(self): return self.a*self.b
lines=[l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
n=int(lines[0]); total=0
for i in range(n):
    p=lines[1+i].split()
    sh=Kvadrat(int(p[1])) if p[0]=='kvadrat' else Togri(int(p[1]),int(p[2]))
    s=sh.yuza(); total+=s; print(s)
print(total)
