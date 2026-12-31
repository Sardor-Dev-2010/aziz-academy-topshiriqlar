import sys
class Talaba:
    def __init__(self, ism, yosh): self.ism, self.yosh = ism, yosh
    @classmethod
    def matndan(cls, matn):
        ism, yosh = matn.split(',')
        return cls(ism, int(yosh))
    @staticmethod
    def kattami(yosh): return yosh >= 18
t=Talaba.matndan(sys.stdin.read().strip())
print(f'{t.ism}, {t.yosh} yosh')
print('Voyaga yetgan' if Talaba.kattami(t.yosh) else 'Voyaga yetmagan')
