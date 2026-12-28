import sys
class Bank:
    def __init__(self, balance):
        self.balance = balance
    def withdraw(self, amount):
        if amount > 0 and self.balance >= amount:
            self.balance -= amount
            return True
        return False

try:
    t = sys.stdin.read().split()
    b, a = int(t[0]), int(t[1])
    if b < 0: raise ValueError
    bank = Bank(b)
    if bank.withdraw(a):
        print('BAL=' + str(bank.balance))
    else:
        print('BAD')
except (ValueError, IndexError):
    print('BAD')
