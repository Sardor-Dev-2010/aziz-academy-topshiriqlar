import sys
class InventoryItem:
    def __init__(self, name, price): self.name, self.price = name, price
    def final_price(self): return self.price
class FoodItem(InventoryItem):
    def final_price(self): return self.price * 1.05
class ElectronicItem(InventoryItem):
    def final_price(self): return self.price * 1.20
try:
    t = sys.stdin.read().split()
    kind, name, price = t[0], t[1], int(t[2])
    if not name or price < 0: raise ValueError
    if kind == 'FOOD': obj = FoodItem(name, price)
    elif kind == 'ELEC': obj = ElectronicItem(name, price)
    else: raise ValueError
    print(int(obj.final_price()))
except (ValueError, IndexError): print('BAD')
