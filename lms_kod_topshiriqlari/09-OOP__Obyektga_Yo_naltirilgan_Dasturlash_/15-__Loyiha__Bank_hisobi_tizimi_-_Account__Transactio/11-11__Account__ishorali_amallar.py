import sys
class Account:
    def __init__(self, balance): self.balance = balance
    def apply(self, op): self.balance += op
lines = [l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
a = Account(int(lines[0]))
for op in lines[1].split(): a.apply(int(op))
print(a.balance)
