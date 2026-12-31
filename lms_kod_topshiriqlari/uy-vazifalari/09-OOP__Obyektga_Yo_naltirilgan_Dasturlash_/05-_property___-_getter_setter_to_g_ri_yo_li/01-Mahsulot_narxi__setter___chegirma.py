import sys
class Product:
    def __init__(self, price): self._price=price; self._errors=0
    @property
    def price(self): return self._price
    @price.setter
    def price(self, v):
        if v<0: self._errors+=1
        else: self._price=v
    @property
    def errors(self): return self._errors
    def discount(self, percent): self._price = self._price*(100-percent)/100
lines=[l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
p=Product(float(lines[0]))
for line in lines[1:]:
    if line=='STOP': break
    parts=line.split()
    if parts[0]=='set': p.price=float(parts[1])
    else: p.discount(float(parts[1]))
print(f'{p.price:.2f}'); print(p.errors)
