import sys
class Version:
    def __init__(self, s): self.t=tuple(int(x) for x in s.split('.'))
    def __lt__(self, other): return self.t < other.t
    def __eq__(self, other): return self.t == other.t
    def __str__(self): return '.'.join(str(x) for x in self.t)
lines=[l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
n=int(lines[0]); vs=[Version(x) for x in lines[1:1+n]]
best=max(vs)
print(best); print(sum(1 for v in vs if v==best))
