class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
    def total_pay(self):
        return self.salary

class Developer(Employee):
    def __init__(self, name, salary, bonus):
        super().__init__(name, salary)
        self.bonus = bonus
    def total_pay(self):
        return self.salary + self.bonus

kind = input().strip()
name = input().strip()
try:
    salary = int(input())
    bonus = 0
    if kind == 'DEV':
        bonus = int(input())
except ValueError:
    print('BAD')
else:
    if kind not in ('EMP', 'DEV') or not name or salary < 0 or bonus < 0:
        print('BAD')
    elif kind == 'EMP':
        print(Employee(name, salary).total_pay())
    else:
        print(Developer(name, salary, bonus).total_pay())
