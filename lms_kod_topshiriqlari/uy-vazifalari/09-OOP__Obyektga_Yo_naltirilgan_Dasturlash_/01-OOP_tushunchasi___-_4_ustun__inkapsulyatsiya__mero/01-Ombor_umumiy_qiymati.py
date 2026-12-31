import sys
class Product:
    def __init__(self, name, price, qty): self.name, self.price, self.qty = name, price, qty
    def total(self): return self.price*self.qty
lines=[l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
n=int(lines[0]); items=[]
for i in range(n):
    name,p,q=lines[1+i].split(); items.append(Product(name,int(p),int(q)))
print(sum(x.total() for x in items))
