import sys
class Employee:
    def __init__(self, base): self.base = base
    def salary(self): return self.base
class Manager(Employee):
    def __init__(self, base, bonus):
        super().__init__(base)
        self.bonus = bonus
    def salary(self): return super().salary() + self.bonus
base, bonus = map(int, sys.stdin.read().split())
print(Manager(base, bonus).salary())
