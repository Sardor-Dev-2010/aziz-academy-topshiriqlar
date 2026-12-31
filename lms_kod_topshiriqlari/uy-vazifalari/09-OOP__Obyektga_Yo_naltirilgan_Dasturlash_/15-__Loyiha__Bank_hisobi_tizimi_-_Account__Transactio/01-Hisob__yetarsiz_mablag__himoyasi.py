import sys
class Account:
    def __init__(self, balance): self.balance=balance; self.rejected=0
    def deposit(self, x): self.balance+=x
    def withdraw(self, x):
        if x>self.balance: self.rejected+=1
        else: self.balance-=x
lines=[l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
a=Account(int(lines[0]))
for line in lines[1:]:
    if line=='STOP': break
    op,x=line.split()
    if op=='deposit': a.deposit(int(x))
    else: a.withdraw(int(x))
print(a.balance); print(a.rejected)
