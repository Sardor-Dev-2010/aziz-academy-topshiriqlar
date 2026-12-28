import sys
class Person:
    def __init__(self, age): self.age = age
    @property
    def age(self): return self._age
    @age.setter
    def age(self, v): self._age = max(0, v)
print(Person(int(sys.stdin.read().strip())).age)
