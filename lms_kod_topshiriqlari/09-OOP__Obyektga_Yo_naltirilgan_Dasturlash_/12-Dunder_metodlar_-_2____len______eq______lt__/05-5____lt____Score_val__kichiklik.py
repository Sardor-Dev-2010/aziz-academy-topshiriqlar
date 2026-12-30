import sys
class Score:
    def __init__(self, val): self.val = val
    def __lt__(self, other): return self.val < other.val
try:
    t=sys.stdin.read().split(); a,b=int(t[0]),int(t[1])
    print('LT' if Score(a)<Score(b) else 'GE')
except (ValueError, IndexError): print('BAD')
