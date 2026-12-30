import sys
class Money:
    def __init__(self, amount, cur): self.amount, self.cur = amount, cur.strip()
    def __lt__(self, other):
        if self.cur != other.cur: raise ValueError
        return self.amount < other.amount
try:
    t=sys.stdin.read().split(); a,ac,b,bc=int(t[0]),t[1],int(t[2]),t[3]
    if not ac.strip() or not bc.strip() or ac.strip()!=bc.strip(): raise ValueError
    print('LT' if Money(a,ac)<Money(b,bc) else 'GE')
except (ValueError, IndexError): print('BAD')
