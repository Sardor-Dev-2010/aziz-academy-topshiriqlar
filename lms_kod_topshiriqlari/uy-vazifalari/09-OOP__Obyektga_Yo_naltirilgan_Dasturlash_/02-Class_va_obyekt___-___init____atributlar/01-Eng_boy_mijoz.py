import sys
class Account:
    def __init__(self, owner, balance): self.owner, self.balance = owner, balance
lines=[l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
n=int(lines[0]); accs=[]
for i in range(n):
    name,b=lines[1+i].split(); accs.append(Account(name,int(b)))
print(max(accs, key=lambda a:a.balance).owner)
