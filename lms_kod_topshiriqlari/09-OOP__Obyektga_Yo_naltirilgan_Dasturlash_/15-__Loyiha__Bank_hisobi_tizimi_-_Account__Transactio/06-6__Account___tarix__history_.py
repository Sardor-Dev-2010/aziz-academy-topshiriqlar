import sys
class Account:
    def __init__(self, balance):
        self.balance = balance
        self.history = []
    def deposit(self, x):
        self.balance += x
        self.history.append(x)
lines = [l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
a = Account(int(lines[0]))
for x in lines[1].split(): a.deposit(int(x))
print(len(a.history), a.balance)
