import sys
class Student:
    def __init__(self, grade): self.grade = grade
class Course:
    def __init__(self): self.students = []
    def add(self, s): self.students.append(s)
    def avg(self): return sum(s.grade for s in self.students) // len(self.students)
c = Course()
for g in sys.stdin.read().split(): c.add(Student(int(g)))
print(c.avg())
