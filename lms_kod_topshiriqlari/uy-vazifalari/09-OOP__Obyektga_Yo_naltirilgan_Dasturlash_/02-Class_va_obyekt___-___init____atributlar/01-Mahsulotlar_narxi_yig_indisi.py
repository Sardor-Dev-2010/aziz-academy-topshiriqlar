import sys
class Product:
    def __init__(self, name, price): self.name, self.price = name, price
lines=[l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
n=int(lines[0]); items=[]
for i in range(n):
    name,p=lines[1+i].split(); items.append(Product(name,int(p)))
print(sum(x.price for x in items))
