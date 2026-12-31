import sys
from abc import ABC, abstractmethod
class Vehicle(ABC):
    def __init__(self, name): self.name=name
    @abstractmethod
    def max_speed(self): pass
    def describe(self): return f'{self.name}: {self.max_speed()} km/h'
class Car(Vehicle):
    def max_speed(self): return 200
class Bike(Vehicle):
    def max_speed(self): return 30
lines=[l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
n=int(lines[0])
for i in range(n):
    tur,nom=lines[1+i].split()
    print({'car':Car,'bike':Bike}[tur](nom).describe())
