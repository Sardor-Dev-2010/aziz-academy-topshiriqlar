import sys
class Employee:
    def __init__(self, name, salary): self.name, self.salary = name, salary
    def pay(self): return self.salary
class Manager(Employee):
    def __init__(self, name, salary, bonus):
        super().__init__(name, salary)
        self.bonus = bonus
    def pay(self): return super().pay() + self.bonus
try:
    t = sys.stdin.read().split()
    name, salary, bonus = t[0], int(t[1]), int(t[2])
    if not name or salary < 0 or bonus < 0: raise ValueError
    print(Manager(name, salary, bonus).pay())
except (ValueError, IndexError): print('BAD')
