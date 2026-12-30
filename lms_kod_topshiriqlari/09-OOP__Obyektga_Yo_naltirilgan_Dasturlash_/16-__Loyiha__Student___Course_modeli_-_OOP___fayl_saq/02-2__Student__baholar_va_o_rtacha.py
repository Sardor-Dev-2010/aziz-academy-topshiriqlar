import sys
class Student:
    def __init__(self): self.grades = []
    def add_grade(self, g): self.grades.append(g)
    def average(self): return sum(self.grades) // len(self.grades)
s = Student()
for g in sys.stdin.read().split(): s.add_grade(int(g))
print(s.average())
