import sys
class Item:
    def __init__(self, price): self.price = price
class Cart:
    def __init__(self): self.items = []
    def add(self, item): self.items.append(item)
    def total(self): return sum(i.price for i in self.items)
cart = Cart()
for p in sys.stdin.read().split(): cart.add(Item(int(p)))
print(cart.total())
