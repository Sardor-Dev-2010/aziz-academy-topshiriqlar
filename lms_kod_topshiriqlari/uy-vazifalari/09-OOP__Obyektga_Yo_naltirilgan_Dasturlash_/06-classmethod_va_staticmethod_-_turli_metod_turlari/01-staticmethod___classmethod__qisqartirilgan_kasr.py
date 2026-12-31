import sys
class Fraction:
    def __init__(self, num, den): self.num, self.den = num, den
    @staticmethod
    def gcd(a,b):
        while b: a,b=b,a%b
        return a
    @classmethod
    def reduced(cls, num, den):
        g=cls.gcd(abs(num),abs(den))
        return cls(num//g, den//g)
    def show(self): return f'{self.num}/{self.den}'
n,d=map(int,sys.stdin.read().split())
print(Fraction.reduced(n,d).show())
