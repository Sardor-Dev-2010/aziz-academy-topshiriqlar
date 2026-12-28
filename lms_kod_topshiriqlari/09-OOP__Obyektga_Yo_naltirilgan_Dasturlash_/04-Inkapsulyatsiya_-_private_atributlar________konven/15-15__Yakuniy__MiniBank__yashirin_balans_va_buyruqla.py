import sys
class MiniBank:
    def __init__(self, balance): self.__balance = balance
    @property
    def balance(self): return self.__balance
    def deposit(self, x):
        if x <= 0: return False
        self.__balance += x
        return True
    def withdraw(self, x):
        if x <= 0 or self.__balance < x: return False
        self.__balance -= x
        return True

try:
    lines = [l.strip() for l in sys.stdin.read().splitlines()]
    b, q = int(lines[0]), int(lines[1])
    if b < 0 or q < 0 or len(lines) < 2 + q: raise ValueError
    bank = MiniBank(b)
    for i in range(2, 2 + q):
        p = lines[i].split()
        if len(p) != 2: raise ValueError
        cmd, amt = p[0], int(p[1])
        if cmd == 'DEP':
            if not bank.deposit(amt): raise ValueError
        elif cmd == 'WDR':
            if not bank.withdraw(amt): raise ValueError
        else:
            raise ValueError
    print('BAL=' + str(bank.balance))
except (ValueError, IndexError): print('BAD')
