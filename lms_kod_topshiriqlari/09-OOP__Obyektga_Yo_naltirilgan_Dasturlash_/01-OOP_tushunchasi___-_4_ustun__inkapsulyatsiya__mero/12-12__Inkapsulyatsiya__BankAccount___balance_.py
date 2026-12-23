class BankAccount:
    def __init__(self, balance):
        self._balance = balance
    def deposit(self, x):
        self._balance += x
    def withdraw(self, x):
        if x <= self._balance:
            self._balance -= x
    def balance(self):
        return self._balance

bal, dep, wd = map(int, input().split())
acc = BankAccount(bal)
acc.deposit(dep)
acc.withdraw(wd)
print(acc.balance())
