import sys
class Account:
    def __init__(self, balance): self.balance = balance
    def transfer(self, other, amount):
        if self.balance >= amount:
            self.balance -= amount
            other.balance += amount
a, b, amount = map(int, sys.stdin.read().split())
acc1, acc2 = Account(a), Account(b)
acc1.transfer(acc2, amount)
print(acc1.balance, acc2.balance)
