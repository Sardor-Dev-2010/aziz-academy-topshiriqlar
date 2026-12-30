import sys
class Engine:
    def start(self): return 'Motor ishladi'
class Car:
    def __init__(self, name): self.name, self.engine = name, Engine()
    def start(self): return self.name + ': ' + self.engine.start()
print(Car(sys.stdin.read().strip()).start())
