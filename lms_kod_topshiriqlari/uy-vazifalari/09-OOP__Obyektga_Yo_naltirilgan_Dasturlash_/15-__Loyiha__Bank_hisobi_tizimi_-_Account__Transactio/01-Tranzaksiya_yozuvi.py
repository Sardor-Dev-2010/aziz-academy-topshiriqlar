import sys
class Transaction:
    def __init__(self, kind, amount): self.kind, self.amount = kind, amount
    def signed(self): return self.amount if self.kind=='in' else -self.amount
lines=[l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
n=int(lines[0]); total=0
for i in range(n):
    kind,amt=lines[1+i].split(); total+=Transaction(kind,int(amt)).signed()
print(total)
