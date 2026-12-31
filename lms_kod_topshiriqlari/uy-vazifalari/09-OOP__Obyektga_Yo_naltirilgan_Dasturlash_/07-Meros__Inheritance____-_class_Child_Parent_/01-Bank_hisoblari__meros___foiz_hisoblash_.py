import sys
class Hisob:
    def __init__(self, egasi, balans): self.egasi, self.balans = egasi, balans
    def foiz(self): return 0
    def yil_oxiri(self): return self.balans+self.foiz()
class OmonatHisob(Hisob):
    def foiz(self): return self.balans*10//100
class JoriyHisob(Hisob): pass
lines=[l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
n=int(lines[0]); accs=[]
for i in range(n):
    tur,egasi,bal=lines[1+i].split()
    accs.append((OmonatHisob if tur=='omonat' else JoriyHisob)(egasi,int(bal)))
for a in sorted(accs,key=lambda a:(-a.yil_oxiri(),a.egasi)): print(a.egasi, a.yil_oxiri())
