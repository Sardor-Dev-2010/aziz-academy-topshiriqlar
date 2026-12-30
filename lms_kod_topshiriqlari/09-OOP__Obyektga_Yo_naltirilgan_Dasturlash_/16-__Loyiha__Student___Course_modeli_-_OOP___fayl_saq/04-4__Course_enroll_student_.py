import sys
class Student:
    def __init__(self, name): self.name = name
class Course:
    def __init__(self): self.students = []
    def enroll(self, s): self.students.append(s)
    def count(self): return len(self.students)
c = Course()
for name in sys.stdin.read().split(): c.enroll(Student(name))
print(c.count())
