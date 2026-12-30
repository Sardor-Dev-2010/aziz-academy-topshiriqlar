import sys
class Version:
    def __init__(self, s):
        parts=s.split('.')
        if len(parts)!=3: raise ValueError
        self.t=tuple(int(x) for x in parts)
        if any(x<0 for x in self.t): raise ValueError
    def __eq__(self, other): return self.t == other.t
    def __lt__(self, other): return self.t < other.t
try:
    t=sys.stdin.read().split(); a,b=Version(t[0]),Version(t[1])
    print('EQ' if a==b else ('LT' if a<b else 'GT'))
except (ValueError, IndexError): print('BAD')
