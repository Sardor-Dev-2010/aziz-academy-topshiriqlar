import sys
class Wallet:
    def __init__(self, balance):
        self.balance = balance
    def add(self, x):
        self.balance += x
        return self

try:
    t = sys.stdin.read().split()
    b, a, c = int(t[0]), int(t[1]), int(t[2])
    if b < 0 or a < 0 or c < 0: raise ValueError
    print(Wallet(b).add(a).add(c).balance)
except (ValueError, IndexError):
    print('BAD')
