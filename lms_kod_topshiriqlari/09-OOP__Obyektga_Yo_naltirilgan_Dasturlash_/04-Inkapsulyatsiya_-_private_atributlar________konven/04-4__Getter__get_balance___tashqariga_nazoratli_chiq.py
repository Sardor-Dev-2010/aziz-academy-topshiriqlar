import sys
class Account:
    def __init__(self, balance): self._balance = balance
    def get_balance(self): return self._balance

try:
    b = int(sys.stdin.read().strip())
    if b < 0: raise ValueError
    print(Account(b).get_balance())
except ValueError: print('BAD')
