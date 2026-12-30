import sys
class Account:
    def __init__(self, balance): self.balance = balance
    def withdraw(self, x):
        if self.balance >= x:
            self.balance -= x
            return 'Yangi balans: ' + str(self.balance)
        return "Xato: mablag' yetarli emas"
b, w = map(int, sys.stdin.read().split())
print(Account(b).withdraw(w))
