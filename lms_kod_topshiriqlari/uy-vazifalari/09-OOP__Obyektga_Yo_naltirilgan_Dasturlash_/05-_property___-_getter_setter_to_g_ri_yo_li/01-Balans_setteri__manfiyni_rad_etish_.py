import sys
class Account:
    def __init__(self, b): self._balance=b
    @property
    def balance(self): return self._balance
    @balance.setter
    def balance(self, v):
        if v>=0: self._balance=v
lines=[l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
a=Account(int(lines[0]))
for line in lines[1:]:
    if line=='STOP': break
    a.balance=int(line.split()[1])
print(a.balance)
