import sys
class Bank:
    def __init__(self, balance):
        self.balance = balance
    def deposit(self, amount):
        if amount > 0:
            self.balance += amount

try:
    t = sys.stdin.read().split()
    b, a = int(t[0]), int(t[1])
    if b < 0 or a <= 0: raise ValueError
    bank = Bank(b)
    bank.deposit(a)
    print(bank.balance)
except (ValueError, IndexError):
    print('BAD')
