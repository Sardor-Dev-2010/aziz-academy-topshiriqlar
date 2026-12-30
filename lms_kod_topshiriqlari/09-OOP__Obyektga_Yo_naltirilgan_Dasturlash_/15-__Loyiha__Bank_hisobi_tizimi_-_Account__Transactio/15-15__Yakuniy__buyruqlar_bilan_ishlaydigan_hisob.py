import sys
class Account:
    def __init__(self): self.balance = 0
    def deposit(self, x): self.balance += x
    def withdraw(self, x):
        if x <= self.balance: self.balance -= x
lines = [l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
n = int(lines[0])
a = Account()
for i in range(1, 1 + n):
    cmd, val = lines[i].split()
    if cmd == 'deposit': a.deposit(int(val))
    else: a.withdraw(int(val))
print(a.balance)
