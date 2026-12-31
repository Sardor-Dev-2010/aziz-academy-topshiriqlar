import sys
from dataclasses import dataclass
@dataclass
class OrderItem:
    name: str
    price: int
    qty: int
    def line_total(self): return self.price*self.qty
lines=[l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
n=int(lines[0]); items=[]
for i in range(n):
    name,p,q=lines[1+i].split(); items.append(OrderItem(name,int(p),int(q)))
print(sum(x.line_total() for x in items))
print(max(items, key=lambda x:x.line_total()).name)
