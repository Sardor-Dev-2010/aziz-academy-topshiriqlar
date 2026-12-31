import sys
class BankAccount:
    def __init__(self, balance): self.__balance=balance; self.__rejected=0
    def deposit(self, x): self.__balance+=x
    def withdraw(self, x):
        if x>self.__balance: self.__rejected+=1
        else: self.__balance-=x
    def get_balance(self): return self.__balance
    def get_rejected(self): return self.__rejected
lines=[l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
a=BankAccount(int(lines[0]))
for line in lines[1:]:
    if line=='STOP': break
    op,x=line.split()
    if op=='deposit': a.deposit(int(x))
    else: a.withdraw(int(x))
print(a.get_balance()); print(a.get_rejected())
