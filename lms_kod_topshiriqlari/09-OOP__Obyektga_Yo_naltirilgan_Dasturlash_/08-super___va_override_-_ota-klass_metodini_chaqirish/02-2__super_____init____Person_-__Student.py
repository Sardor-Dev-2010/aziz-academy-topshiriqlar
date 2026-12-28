import sys
class Person:
    def __init__(self, name, age): self.name, self.age = name, age
class Student(Person):
    def __init__(self, name, age, school):
        super().__init__(name, age)
        self.school = school
    def info(self): return self.name + ', ' + str(self.age) + ', ' + self.school
name, age, school = sys.stdin.read().split()
print(Student(name, int(age), school).info())
