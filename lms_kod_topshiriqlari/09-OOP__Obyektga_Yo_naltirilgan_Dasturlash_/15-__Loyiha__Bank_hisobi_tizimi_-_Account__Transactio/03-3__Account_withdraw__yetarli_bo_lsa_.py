import sys
class Account:
    def __init__(self, balance): self.balance = balance
    def withdraw(self, x):
        if self.balance >= x:
            self.balance -= x
            return 'OK'
        return "Mablag' yetarli emas"
b, w = map(int, sys.stdin.read().split())
print(Account(b).withdraw(w))
