class Dog:
    def __init__(self, name):
        self.name = name
    def bark(self):
        return self.name + ': Vov!'

d = Dog(input())
print(d.bark())
