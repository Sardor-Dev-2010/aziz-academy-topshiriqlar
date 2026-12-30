import sys
class Student:
    def __init__(self, name, grade): self.name, self.grade = name, grade
    def __str__(self): return f'{self.name} ({self.grade})'
name, grade = sys.stdin.read().split()
print(Student(name, int(grade)))
