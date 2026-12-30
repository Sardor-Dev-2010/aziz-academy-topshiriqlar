import sys
class Queue:
    def __init__(self, items): self.items = list(items)
    def __len__(self): return len(self.items)
    def enq(self, x): self.items.append(x)
    def deq(self):
        if not self.items: raise ValueError
        self.items.pop(0)
try:
    lines=[l.strip() for l in sys.stdin.read().splitlines()]
    n=int(lines[0])
    if n<0: raise ValueError
    items=lines[1:1+n]
    if len(items)!=n or any(not x for x in items): raise ValueError
    q=Queue(items)
    op=lines[1+n]
    if op=='ENQ':
        x=lines[2+n]
        if not x: raise ValueError
        q.enq(x)
    elif op=='DEQ': q.deq()
    else: raise ValueError
    print(len(q))
except (ValueError, IndexError): print('BAD')
