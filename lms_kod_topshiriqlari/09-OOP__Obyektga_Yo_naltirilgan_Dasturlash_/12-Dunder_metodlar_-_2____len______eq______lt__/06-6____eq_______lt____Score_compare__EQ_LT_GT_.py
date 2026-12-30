import sys
class Score:
    def __init__(self, val): self.val = val
    def __eq__(self, other): return self.val == other.val
    def __lt__(self, other): return self.val < other.val
try:
    t=sys.stdin.read().split(); a,b=int(t[0]),int(t[1])
    sa,sb=Score(a),Score(b)
    print('EQ' if sa==sb else ('LT' if sa<sb else 'GT'))
except (ValueError, IndexError): print('BAD')
