import sys
class Account:
    def __init__(self, balance): self._balance = balance
    def deposit(self, amount):
        if amount > 0: self._balance += amount

try:
    t = sys.stdin.read().split()
    b, a = int(t[0]), int(t[1])
    if b < 0 or a <= 0: raise ValueError
    acc = Account(b)
    acc.deposit(a)
    print('BAL=' + str(acc._balance))
except (ValueError, IndexError): print('BAD')
