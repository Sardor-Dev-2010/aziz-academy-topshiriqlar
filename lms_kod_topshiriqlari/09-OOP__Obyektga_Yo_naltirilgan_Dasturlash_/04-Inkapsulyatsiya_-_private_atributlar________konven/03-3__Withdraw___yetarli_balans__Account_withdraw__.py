import sys
class Account:
    def __init__(self, balance): self._balance = balance
    def withdraw(self, amount):
        if amount > 0 and self._balance >= amount:
            self._balance -= amount
            return True
        return False

try:
    t = sys.stdin.read().split()
    b, a = int(t[0]), int(t[1])
    if b < 0: raise ValueError
    acc = Account(b)
    if not acc.withdraw(a): raise ValueError
    print('BAL=' + str(acc._balance))
except (ValueError, IndexError): print('BAD')
