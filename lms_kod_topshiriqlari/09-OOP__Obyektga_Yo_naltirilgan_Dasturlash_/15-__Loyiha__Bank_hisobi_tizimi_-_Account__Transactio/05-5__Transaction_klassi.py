import sys
class Transaction:
    def __init__(self, kind, amount): self.kind, self.amount = kind, amount
    def show(self): return f'{self.kind}: {self.amount}'
kind, amount = sys.stdin.read().split()
print(Transaction(kind, amount).show())
