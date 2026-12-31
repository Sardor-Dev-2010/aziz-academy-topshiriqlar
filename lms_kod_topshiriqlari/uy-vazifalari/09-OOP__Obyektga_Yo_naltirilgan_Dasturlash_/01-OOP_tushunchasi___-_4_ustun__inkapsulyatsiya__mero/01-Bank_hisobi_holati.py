import sys
class BankAccount:
    def __init__(self, balance): self._balance=balance
    def deposit(self, x): self._balance+=x
    def withdraw(self, x): self._balance-=x
lines=[l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
acc=BankAccount(int(lines[0])); m=int(lines[1])
for i in range(m):
    op,x=lines[2+i].split()
    if op=='kirim': acc.deposit(int(x))
    else: acc.withdraw(int(x))
print(acc._balance)
