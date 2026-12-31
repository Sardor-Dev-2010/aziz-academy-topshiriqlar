import sys
class Transaction:
    def __init__(self, kind, amount): self.kind, self.amount = kind, amount
class Account:
    def __init__(self, balance): self.balance=balance; self.history=[]
    def apply(self, t):
        if t.kind=='in': self.balance+=t.amount
        else: self.balance-=t.amount
        self.history.append(t)
lines=[l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
a=Account(int(lines[0])); n=int(lines[1])
for i in range(n):
    kind,amt=lines[2+i].split(); a.apply(Transaction(kind,int(amt)))
print(a.balance); print(len(a.history))
