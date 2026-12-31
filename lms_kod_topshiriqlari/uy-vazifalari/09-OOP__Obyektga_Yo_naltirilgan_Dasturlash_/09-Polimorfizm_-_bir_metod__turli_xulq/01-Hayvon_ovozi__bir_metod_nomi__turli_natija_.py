import sys
class It:
    def ovoz(self): return 'Vov'
class Mushuk:
    def ovoz(self): return 'Miyov'
class Sigir:
    def ovoz(self): return 'Mu'
print({'it':It,'mushuk':Mushuk,'sigir':Sigir}[sys.stdin.read().strip()]().ovoz())
