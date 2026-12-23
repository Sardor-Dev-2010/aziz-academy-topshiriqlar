class Account:
    def __init__(self, balance):
        self._balance = balance
    def deposit(self, amount):
        self._balance += amount
    def withdraw(self, amount):
        if amount > self._balance:
            raise ValueError
        self._balance -= amount

try:
    bal = int(input())
    op = input().strip()
    amount = int(input())
except ValueError:
    print('BAD')
else:
    if bal < 0 or amount <= 0 or op not in ('DEPOSIT', 'WITHDRAW'):
        print('BAD')
    else:
        acc = Account(bal)
        try:
            if op == 'DEPOSIT':
                acc.deposit(amount)
            else:
                acc.withdraw(amount)
        except ValueError:
            print('BAD')
        else:
            print('BALANCE=' + str(acc._balance))
