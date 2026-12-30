import sys
class Account:
    def __init__(self, balance): self.balance = balance
    def deposit(self, x): self.balance += x
b, d = map(int, sys.stdin.read().split())
a = Account(b); a.deposit(d)
print(a.balance)
