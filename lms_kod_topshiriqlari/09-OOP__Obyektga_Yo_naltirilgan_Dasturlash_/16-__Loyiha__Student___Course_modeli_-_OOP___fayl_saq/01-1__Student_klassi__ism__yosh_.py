import sys
class Student:
    def __init__(self, name, age): self.name, self.age = name, age
    def info(self): return f'{self.name}, {self.age} yosh'
name, age = sys.stdin.read().split()
print(Student(name, int(age)).info())
