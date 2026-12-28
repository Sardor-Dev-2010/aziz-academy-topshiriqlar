import sys
class Payment:
    def pay(self, amount): raise NotImplementedError
class CashPayment(Payment):
    def pay(self, amount): return 'CASH:' + str(amount)
class CardPayment(Payment):
    def pay(self, amount): return 'CARD:' + str(amount)
try:
    t = sys.stdin.read().split()
    kind, amount = t[0], int(t[1])
    if amount <= 0: raise ValueError
    if kind == 'CASH': print(CashPayment().pay(amount))
    elif kind == 'CARD': print(CardPayment().pay(amount))
    else: raise ValueError
except (ValueError, IndexError): print('BAD')
