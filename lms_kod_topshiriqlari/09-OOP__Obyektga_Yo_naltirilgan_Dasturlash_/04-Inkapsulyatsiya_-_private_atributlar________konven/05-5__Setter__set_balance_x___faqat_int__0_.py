import sys
class Account:
    def __init__(self, balance): self._balance = balance
    def set_balance(self, x):
        if x >= 0: self._balance = x

try:
    t = sys.stdin.read().split()
    b, nb = int(t[0]), int(t[1])
    if b < 0 or nb < 0: raise ValueError
    acc = Account(b)
    acc.set_balance(nb)
    print('BAL=' + str(acc._balance))
except (ValueError, IndexError): print('BAD')
