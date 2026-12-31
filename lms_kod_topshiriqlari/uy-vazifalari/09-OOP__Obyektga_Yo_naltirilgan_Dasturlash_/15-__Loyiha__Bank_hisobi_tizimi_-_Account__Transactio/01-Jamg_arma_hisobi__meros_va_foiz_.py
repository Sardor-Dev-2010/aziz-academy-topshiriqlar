import sys
class Account:
    def __init__(self, balance): self.balance=balance
    def month_end(self): pass
class SavingsAccount(Account):
    def __init__(self, balance, rate):
        super().__init__(balance); self.rate=rate
    def month_end(self): self.balance += self.balance*self.rate//100
lines=[l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
n=int(lines[0]); accs=[]
for i in range(n):
    p=lines[1+i].split()
    if p[0]=='current': accs.append(Account(int(p[1])))
    else: accs.append(SavingsAccount(int(p[1]),int(p[2])))
for a in accs: a.month_end()
print(sum(a.balance for a in accs))
