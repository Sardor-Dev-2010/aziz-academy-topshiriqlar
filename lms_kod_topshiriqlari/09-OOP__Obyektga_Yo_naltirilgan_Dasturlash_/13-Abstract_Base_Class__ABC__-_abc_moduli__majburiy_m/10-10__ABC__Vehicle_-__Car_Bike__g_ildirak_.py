import sys
from abc import ABC, abstractmethod
class Vehicle(ABC):
    @abstractmethod
    def wheels(self): pass
class Car(Vehicle):
    def wheels(self): return 4
class Bike(Vehicle):
    def wheels(self): return 2
kind = sys.stdin.read().strip()
print(Car().wheels() if kind == 'car' else Bike().wheels())
