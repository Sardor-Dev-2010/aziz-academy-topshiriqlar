import sys
class SetLike:
    def __init__(self, items): self.items = list(dict.fromkeys(items))
    def __len__(self): return len(self.items)
    def __eq__(self, other): return set(self.items) == set(other.items)
try:
    t=sys.stdin.read().split()
    n=int(t[0]); a=t[1:1+n]
    m=int(t[1+n]); b=t[2+n:2+n+m]
    if n<0 or m<0 or len(a)!=n or len(b)!=m: raise ValueError
    s1,s2=SetLike(a),SetLike(b)
    print('LEN1=' + str(len(s1)) + ' LEN2=' + str(len(s2)))
    print('EQ' if s1==s2 else 'NEQ')
except (ValueError, IndexError): print('BAD')
