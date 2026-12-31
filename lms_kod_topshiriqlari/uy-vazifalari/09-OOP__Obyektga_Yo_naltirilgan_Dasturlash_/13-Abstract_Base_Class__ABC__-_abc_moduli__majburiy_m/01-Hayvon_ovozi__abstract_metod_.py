import sys
from abc import ABC, abstractmethod
class Animal(ABC):
    @abstractmethod
    def sound(self): pass
class Dog(Animal):
    def sound(self): return 'Vov'
class Cat(Animal):
    def sound(self): return 'Miyov'
print({'dog':Dog,'cat':Cat}[sys.stdin.read().strip()]().sound())
