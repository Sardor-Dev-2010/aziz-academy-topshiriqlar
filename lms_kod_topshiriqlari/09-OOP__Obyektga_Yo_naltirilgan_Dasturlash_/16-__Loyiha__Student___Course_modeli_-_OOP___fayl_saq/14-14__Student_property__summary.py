import sys
class Student:
    def __init__(self, name, age, grade): self.name, self.age, self.grade = name, age, grade
    @property
    def summary(self): return f'{self.name}, {self.age}, baho: {self.grade}'
name, age, grade = sys.stdin.read().split()
print(Student(name, int(age), int(grade)).summary)
