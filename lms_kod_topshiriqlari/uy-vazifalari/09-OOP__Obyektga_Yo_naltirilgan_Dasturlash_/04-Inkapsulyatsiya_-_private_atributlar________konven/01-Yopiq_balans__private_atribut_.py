import sys
class BankAccount:
    def __init__(self, balance): self.__balance=balance
    def deposit(self, amount): self.__balance+=amount
    def get_balance(self): return self.__balance
b,d=map(int,sys.stdin.read().split())
a=BankAccount(b); a.deposit(d)
print(a.get_balance())
