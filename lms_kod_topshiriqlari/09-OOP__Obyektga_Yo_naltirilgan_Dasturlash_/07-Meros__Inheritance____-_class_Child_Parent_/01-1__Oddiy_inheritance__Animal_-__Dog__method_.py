import sys
class Animal:
    def __init__(self, name): self.name = name
class Dog(Animal):
    def bark(self): return self.name + ': woof'
try:
    name = sys.stdin.read().strip()
    if not name: raise ValueError
    print(Dog(name).bark())
except ValueError: print('BAD')
