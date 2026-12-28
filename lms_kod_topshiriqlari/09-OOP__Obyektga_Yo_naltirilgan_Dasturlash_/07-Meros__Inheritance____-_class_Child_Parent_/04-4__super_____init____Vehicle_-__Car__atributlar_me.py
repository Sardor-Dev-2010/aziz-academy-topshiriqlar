import sys
class Vehicle:
    def __init__(self, brand, year): self.brand, self.year = brand, year
class Car(Vehicle):
    def __init__(self, brand, year, doors):
        super().__init__(brand, year)
        self.doors = doors
    def info(self): return self.brand + ' ' + str(self.year) + ' doors=' + str(self.doors)
try:
    t = sys.stdin.read().split()
    brand, year, doors = t[0], int(t[1]), int(t[2])
    if not brand or not (1886 <= year <= 2100) or not (2 <= doors <= 6): raise ValueError
    print(Car(brand, year, doors).info())
except (ValueError, IndexError): print('BAD')
