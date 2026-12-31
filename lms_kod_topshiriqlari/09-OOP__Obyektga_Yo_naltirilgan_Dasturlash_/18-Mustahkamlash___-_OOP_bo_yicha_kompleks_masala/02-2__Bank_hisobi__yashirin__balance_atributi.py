import sys
class BankAccount:
    def __init__(self, balance): self._balance = balance
    def deposit(self, amount):
        if amount > 0: self._balance += amount
    def withdraw(self, amount):
        if 0 < amount <= self._balance: self._balance -= amount
    def get_balance(self): return self._balance
try:
    lines=[l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
    b, q = int(lines[0]), int(lines[1])
    if b<0 or q<0 or len(lines)<2+q: raise ValueError
    acc=BankAccount(b)
    for i in range(2, 2+q):
        p=lines[i].split()
        if len(p)!=2: raise ValueError
        amt=int(p[1])
        if p[0]=='DEP': acc.deposit(amt)
        elif p[0]=='WDR': acc.withdraw(amt)
        else: raise ValueError
    print(acc.get_balance())
except (ValueError, IndexError): print('BAD')
