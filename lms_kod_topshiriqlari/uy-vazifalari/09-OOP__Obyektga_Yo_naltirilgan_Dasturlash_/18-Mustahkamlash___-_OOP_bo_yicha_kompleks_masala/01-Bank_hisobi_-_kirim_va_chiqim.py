import sys
class BankHisob:
    def __init__(self, balans): self.balans=balans
    def kirim(self, summa): self.balans+=summa
    def chiqim(self, summa):
        if summa<=self.balans: self.balans-=summa
lines=[l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
b=BankHisob(int(lines[0])); n=int(lines[1])
for i in range(n):
    op,s=lines[2+i].split()
    if op=='kirim': b.kirim(int(s))
    else: b.chiqim(int(s))
print(b.balans)
