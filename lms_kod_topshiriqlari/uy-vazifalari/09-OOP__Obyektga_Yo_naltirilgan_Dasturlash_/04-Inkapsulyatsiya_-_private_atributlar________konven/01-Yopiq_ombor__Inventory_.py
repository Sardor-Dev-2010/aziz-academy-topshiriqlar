import sys
class Inventory:
    def __init__(self): self.__stock={}; self.__rejected=0
    def add(self, name, qty): self.__stock[name]=self.__stock.get(name,0)+qty
    def sell(self, name, qty):
        if self.__stock.get(name,0)>=qty: self.__stock[name]-=qty
        else: self.__rejected+=1
    def total(self): return sum(self.__stock.values())
    def get_rejected(self): return self.__rejected
inv=Inventory()
for line in sys.stdin.read().splitlines():
    line=line.strip()
    if line=='STOP': break
    op,name,qty=line.split()
    if op=='add': inv.add(name,int(qty))
    else: inv.sell(name,int(qty))
print(inv.total()); print(inv.get_rejected())
