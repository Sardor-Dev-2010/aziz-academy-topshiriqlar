import sys
class It:
    def ovoz(self): return 'Vov'
    def oyoq(self): return 4
class Tovuq:
    def ovoz(self): return 'Qaqaqa'
    def oyoq(self): return 2
class Ilon:
    def ovoz(self): return 'Sss'
    def oyoq(self): return 0
lines=[l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
n=int(lines[0]); legs=0
for i in range(n):
    tur,nom=lines[1+i].split()
    a={'it':It,'tovuq':Tovuq,'ilon':Ilon}[tur]()
    print(f'{nom}: {a.ovoz()}'); legs+=a.oyoq()
print('Jami oyoq:', legs)
