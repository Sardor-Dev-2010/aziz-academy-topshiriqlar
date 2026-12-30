import sys
class Person:
    def __init__(self, name): self.name = name
class Student(Person):
    def __init__(self, name, grade):
        super().__init__(name)
        self.grade = grade
    def info(self): return self.name + ' grade=' + str(self.grade)

try:
    t = sys.stdin.read().split()
    name, grade = t[0], int(t[1])
    if not name.strip() or not (1 <= grade <= 11): raise ValueError
    print(Student(name, grade).info())
except (ValueError, IndexError): print('BAD')
