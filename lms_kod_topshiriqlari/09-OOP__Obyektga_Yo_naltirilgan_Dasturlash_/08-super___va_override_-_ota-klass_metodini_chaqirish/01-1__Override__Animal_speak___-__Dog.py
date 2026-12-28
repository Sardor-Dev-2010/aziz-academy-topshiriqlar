import sys
class Animal:
    def __init__(self, name): self.name = name
    def speak(self): return self.name + ': ...'
class Dog(Animal):
    def speak(self): return self.name + ': Vov'
print(Dog(sys.stdin.read().strip()).speak())
