import sys
class Vehicle:
    def __init__(self, brand): self.brand = brand
class Car(Vehicle):
    def __init__(self, brand, doors):
        super().__init__(brand)
        self.doors = doors
    def info(self): return self.brand + ': ' + str(self.doors) + ' eshik'
brand, doors = sys.stdin.read().split()
print(Car(brand, int(doors)).info())
