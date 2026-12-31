import sys
class Buyurtma:
    def __init__(self, summa): self.summa=summa
    def yakuniy(self): return self.summa
class AksiyaBuyurtma(Buyurtma):
    def yakuniy(self): return super().yakuniy()*90//100
class VIPBuyurtma(AksiyaBuyurtma):
    def yakuniy(self): return super().yakuniy()*95//100
lines=[l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
n=int(lines[0]); total=0
for i in range(n):
    tur,summa=lines[1+i].split()
    cls={'oddiy':Buyurtma,'aksiya':AksiyaBuyurtma,'vip':VIPBuyurtma}[tur]
    v=cls(int(summa)).yakuniy(); total+=v; print(v)
print('Jami:', total)
