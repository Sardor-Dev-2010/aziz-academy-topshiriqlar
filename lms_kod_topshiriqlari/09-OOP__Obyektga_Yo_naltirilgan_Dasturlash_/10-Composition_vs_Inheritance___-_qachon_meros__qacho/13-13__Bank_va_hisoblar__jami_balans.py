import sys
class Account:
    def __init__(self, balance): self.balance = balance
class Bank:
    def __init__(self): self.accounts = []
    def add(self, a): self.accounts.append(a)
    def total(self): return sum(a.balance for a in self.accounts)
bank = Bank()
for b in sys.stdin.read().split(): bank.add(Account(int(b)))
print(bank.total())
