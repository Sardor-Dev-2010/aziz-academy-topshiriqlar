import sys
class Mahsulot:
    def __init__(self, nom, soni): self.nom, self.soni = nom, soni
    def __str__(self): return f'{self.nom}: {self.soni}'
class Ombor:
    def __init__(self): self.items = {}
    def kirim(self, nom, soni):
        if nom in self.items: self.items[nom].soni += soni
        else: self.items[nom] = Mahsulot(nom, soni)
    def sotuv(self, nom, soni):
        if nom in self.items and self.items[nom].soni >= soni:
            self.items[nom].soni -= soni
            return True
        return False
lines=[l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
n=int(lines[0])
o=Ombor()
for i in range(1, 1+n):
    cmd, nom, soni = lines[i].split()
    soni=int(soni)
    if cmd=='kirim': o.kirim(nom, soni)
    elif not o.sotuv(nom, soni): print('Yetarli emas:', nom)
for nom in sorted(o.items): print(o.items[nom])
