import sys
class Library:
    def __init__(self, titles): self.titles = titles
    def __len__(self): return len(self.titles)
    def __eq__(self, other): return self.titles == other.titles
    def __lt__(self, other): return len(self.titles) < len(other.titles)
try:
    t=sys.stdin.read().split()
    n=int(t[0]); a=[x.strip() for x in t[1:1+n]]
    m=int(t[1+n]); b=[x.strip() for x in t[2+n:2+n+m]]
    if n<0 or m<0 or len(a)!=n or len(b)!=m or any(not x for x in a+b): raise ValueError
    l1,l2=Library(a),Library(b)
    print('LEN1='+str(len(l1))+' LEN2='+str(len(l2)))
    print('EQ' if l1==l2 else 'NEQ')
    print('LT' if l1<l2 else 'GE')
except (ValueError, IndexError): print('BAD')
