import sys
class Student:
    def __init__(self, grade): self.grade = grade
    def passed(self): return self.grade >= 60
class Course:
    def __init__(self): self.students = []
    def add(self, s): self.students.append(s)
    def passed_count(self): return sum(1 for s in self.students if s.passed())
c = Course()
for g in sys.stdin.read().split(): c.add(Student(int(g)))
print(c.passed_count())
