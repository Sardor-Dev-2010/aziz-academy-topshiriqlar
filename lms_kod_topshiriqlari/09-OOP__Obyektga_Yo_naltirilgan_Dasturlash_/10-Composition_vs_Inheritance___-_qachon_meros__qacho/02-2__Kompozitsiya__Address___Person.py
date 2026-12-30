import sys
class Address:
    def __init__(self, city): self.city = city
class Person:
    def __init__(self, name, city): self.name, self.address = name, Address(city)
    def info(self): return self.name + ' - ' + self.address.city
name, city = sys.stdin.read().split()
print(Person(name, city).info())
