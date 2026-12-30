import sys
class Engine:
    def __init__(self, hp): self.hp = hp
class Car:
    def __init__(self, hp, wheels): self.engine, self.wheels = Engine(hp), wheels
    def info(self): return str(self.engine.hp) + " ot kuchi, " + str(self.wheels) + " g'ildirak"
hp, wheels = map(int, sys.stdin.read().split())
print(Car(hp, wheels).info())
