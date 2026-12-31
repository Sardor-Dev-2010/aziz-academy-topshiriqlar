import sys
class Account:
    count=0; total_balance=0
    def __init__(self, balance):
        Account.count+=1; Account.total_balance+=balance
    @classmethod
    def summary(cls): return cls.count, cls.total_balance
v=[int(x) for x in sys.stdin.read().split()]
for b in v[1:1+v[0]]: Account(b)
c,t=Account.summary()
print(c); print(t)
