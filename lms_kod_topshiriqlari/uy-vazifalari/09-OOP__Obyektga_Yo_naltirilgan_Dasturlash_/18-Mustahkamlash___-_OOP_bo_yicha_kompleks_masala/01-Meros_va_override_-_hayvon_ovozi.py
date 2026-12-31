import sys
class Hayvon:
    def ovoz(self): pass
class It(Hayvon):
    def ovoz(self): return 'Vov'
class Mushuk(Hayvon):
    def ovoz(self): return 'Miyov'
print({'it':It,'mushuk':Mushuk}[sys.stdin.read().strip()]().ovoz())
