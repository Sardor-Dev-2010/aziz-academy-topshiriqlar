import sys
class Animal:
    def __init__(self, name): self.name = name
    def speak(self): return self.name + ': ...'
class Dog(Animal):
    def speak(self): return self.name + ': woof'
class Cat(Animal):
    def speak(self): return self.name + ': meow'

try:
    t = sys.stdin.read().split()
    kind, name = t[0], t[1]
    if not name.strip(): raise ValueError
    obj = {'DOG': Dog, 'CAT': Cat}[kind](name)
    print(obj.speak())
except (ValueError, IndexError, KeyError): print('BAD')
