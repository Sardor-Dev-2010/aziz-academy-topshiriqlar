import sys
class Account:
    def __init__(self, owner, balance): self.owner, self.balance = owner, balance
    def __str__(self): return f"{self.owner}: {self.balance} so'm"
owner, bal = sys.stdin.read().split()
print(Account(owner, int(bal)))
