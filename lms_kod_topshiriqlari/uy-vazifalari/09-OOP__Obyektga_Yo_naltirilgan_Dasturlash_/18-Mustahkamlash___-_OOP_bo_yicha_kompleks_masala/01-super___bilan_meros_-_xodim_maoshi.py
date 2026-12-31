import sys
class Xodim:
    def __init__(self, maosh): self.maosh=maosh
    def hisobla(self): return self.maosh
class Menejer(Xodim):
    def __init__(self, maosh, bonus):
        super().__init__(maosh); self.bonus=bonus
    def hisobla(self): return super().hisobla()+self.bonus
lines=[l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
if lines[0]=='xodim': obj=Xodim(int(lines[1]))
else: obj=Menejer(int(lines[1]),int(lines[2]))
print(obj.hisobla())
