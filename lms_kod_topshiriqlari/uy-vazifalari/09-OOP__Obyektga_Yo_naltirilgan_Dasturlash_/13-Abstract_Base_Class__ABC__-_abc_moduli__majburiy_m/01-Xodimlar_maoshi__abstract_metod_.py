import sys
from abc import ABC, abstractmethod
class Employee(ABC):
    @abstractmethod
    def monthly_salary(self): pass
class FullTime(Employee):
    def __init__(self, salary): self.salary=salary
    def monthly_salary(self): return self.salary
class Hourly(Employee):
    def __init__(self, rate, hours): self.rate, self.hours = rate, hours
    def monthly_salary(self): return self.rate*self.hours
lines=[l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
n=int(lines[0]); emps=[]
for i in range(n):
    p=lines[1+i].split()
    emps.append(FullTime(int(p[1])) if p[0]=='full' else Hourly(int(p[1]),int(p[2])))
print(sum(e.monthly_salary() for e in emps))
