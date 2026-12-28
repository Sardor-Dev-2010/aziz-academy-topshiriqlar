import sys
class Harorat:
    def __init__(self, daraja):
        self.daraja = daraja
        if daraja < 10:
            self.holat = 'sovuq'
        elif daraja <= 24:
            self.holat = 'iliq'
        else:
            self.holat = 'issiq'

h = Harorat(int(sys.stdin.read().strip()))
print(str(h.daraja) + ' daraja: ' + h.holat)
