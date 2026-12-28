import sys
class Discount:
    def total(self, price): return price
class StudentDiscount(Discount):
    def total(self, price): return price * 0.8
try:
    t = sys.stdin.read().split()
    kind, price = t[0], int(t[1])
    if price < 0: raise ValueError
    if kind == 'BASE': print(int(Discount().total(price)))
    elif kind == 'STUDENT': print(int(StudentDiscount().total(price)))
    else: raise ValueError
except (ValueError, IndexError): print('BAD')
