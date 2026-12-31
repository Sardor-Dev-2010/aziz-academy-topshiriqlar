import sys
class Shakl:
    def yuza(self): return 0
class Kvadrat(Shakl):
    def __init__(self, a): self.a = a
    def yuza(self): return self.a * self.a
class Tortburchak(Shakl):
    def __init__(self, a, b): self.a, self.b = a, b
    def yuza(self): return self.a * self.b
lines=[l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
n=int(lines[0])
shakllar=[]
for i in range(1, 1+n):
    p=lines[i].split()
    shakllar.append(Kvadrat(int(p[1])) if p[0]=='kvadrat' else Tortburchak(int(p[1]), int(p[2])))
total=0
for sh in shakllar:
    s=sh.yuza(); total+=s; print(s)
print('Jami:', total)
