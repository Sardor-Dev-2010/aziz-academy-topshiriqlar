import sys
class BankAccount:
    def __init__(self, balance): self.balance=balance
    def deposit(self, x): self.balance+=x
    def withdraw(self, x):
        if x<=self.balance: self.balance-=x
lines=[l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
acc=BankAccount(int(lines[0]))
for line in lines[1:]:
    if line=='STOP': break
    op,x=line.split()
    if op=='deposit': acc.deposit(int(x))
    else: acc.withdraw(int(x))
print(acc.balance)
